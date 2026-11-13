"""Offline bounded compositing; no generation, network, or automatic resizing."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
from PIL import Image


def file_hash(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def pixels(path):
    with Image.open(path) as image:
        if image.mode not in ("RGB", "RGBA"):
            raise ValueError("Original and candidate must be 8-bit RGB/RGBA")
        image.load()
        return np.array(image), image.mode, {
            key: image.info[key] for key in ("icc_profile", "exif") if key in image.info
        }


def mask(path, size, *, binary):
    with Image.open(path) as image:
        if image.format != "PNG" or image.mode != "L" or image.size != size:
            raise ValueError("Masks must be original-size L-mode PNG")
        values = np.array(image)
    if binary:
        if not np.all((values == 0) | (values == 255)):
            raise ValueError("Boundary values must be 0 and 255")
        if not np.any(values) or np.all(values):
            raise ValueError("Boundary must permit some pixels and protect some pixels")
    return values


def new_paths(inputs, outputs):
    sources = {Path(path).resolve() for path in inputs}
    targets = [Path(path).resolve() for path in outputs]
    if len(set(targets)) != len(targets):
        raise ValueError("Image and report output must have different paths")
    for name, target in zip(outputs, targets):
        if target in sources or Path(name).exists():
            raise ValueError("Refusing to overwrite an input or existing output")
        if not Path(name).parent.is_dir():
            raise ValueError("Output directory must already exist")


def comparison(original, edited, allowed):
    if original.shape != edited.shape:
        raise ValueError("Output dimensions and channel count must match original")
    changed = np.any(original != edited, axis=2)
    count = int(np.count_nonzero(changed & ~allowed))
    return {
        "preservation_pass": count == 0,
        "dimensions": [int(original.shape[1]), int(original.shape[0])],
        "protected_pixels": int(np.count_nonzero(~allowed)),
        "outside_changed_pixels": count,
        "inside_changed_pixels": int(np.count_nonzero(changed & allowed)),
        "visual_acceptance": "NOT_EVALUATED",
    }


def prepare(candidate_path, output_path, *, size=400):
    """Normalize only an opaque square candidate; never resize the master."""
    candidate_path, output_path = Path(candidate_path), Path(output_path)
    new_paths([candidate_path], [output_path])
    if output_path.suffix.lower() != ".png":
        raise ValueError("Prepared candidate must be PNG")
    if not isinstance(size, int) or size <= 0:
        raise ValueError("Target size must be a positive integer")
    data, mode, metadata = pixels(candidate_path)
    height, width = data.shape[:2]
    if height != width or width < size:
        raise ValueError("Candidate must have square framing and meet target resolution")
    with Image.open(candidate_path) as image:
        if image.getexif().get(274, 1) != 1:
            raise ValueError("Unexpected candidate orientation requires review")
    if mode == "RGBA":
        if not np.all(data[:, :, 3] == 255):
            raise ValueError("Transparent candidate requires review")
        data = data[:, :, :3]
    image = Image.fromarray(data)
    if width != size:
        image = image.resize((size, size), Image.Resampling.LANCZOS)
    with output_path.open("xb") as stream:
        image.save(stream, format="PNG", **metadata)
    return {"input_size": [width, height], "output_size": [size, size],
            "resized_candidate_only": width != size,
            "removed_opaque_alpha": mode == "RGBA",
            "candidate_sha256": file_hash(candidate_path),
            "prepared_sha256": file_hash(output_path),
            "framing_alignment": "REQUIRES_VISUAL_INSPECTION"}


def verify(master_path, edited_path, boundary_path):
    original, mode, _ = pixels(master_path)
    edited, edited_mode, _ = pixels(edited_path)
    if mode != edited_mode:
        raise ValueError("Output mode must match original")
    allowed = mask(boundary_path, (original.shape[1], original.shape[0]), binary=True) != 0
    report = comparison(original, edited, allowed)
    report.update(mode=mode, master_sha256=file_hash(master_path),
                  edited_sha256=file_hash(edited_path), boundary_sha256=file_hash(boundary_path))
    return report


def compose(master_path, candidate_path, boundary_path, output_path, report_path,
            *, blend_path=None, origin=(0, 0)):
    paths = list(map(Path, (master_path, candidate_path, boundary_path, output_path, report_path)))
    master_path, candidate_path, boundary_path, output_path, report_path = paths
    blend_path = Path(blend_path) if blend_path is not None else None
    inputs = paths[:3] + ([blend_path] if blend_path else [])
    new_paths(inputs, [output_path, report_path])
    if output_path.suffix.lower() != ".png":
        raise ValueError("Composite output must be lossless PNG")
    hashes = [file_hash(path) for path in inputs]
    original, mode, metadata = pixels(master_path)
    candidate, candidate_mode, _ = pixels(candidate_path)
    if mode != candidate_mode:
        raise ValueError("Candidate mode must match original; no implicit conversion")
    height, width = original.shape[:2]
    patch_height, patch_width = candidate.shape[:2]
    left, top = origin
    if (not isinstance(left, int) or not isinstance(top, int) or left < 0 or top < 0
            or left + patch_width > width or top + patch_height > height):
        raise ValueError("Candidate placement must fit original pixel coordinates")
    boundary = mask(boundary_path, (width, height), binary=True)
    blend = mask(blend_path, (width, height), binary=False) if blend_path else boundary
    if np.any((blend != 0) & (boundary == 0)):
        raise ValueError("Blending outside approved boundary is forbidden")
    if not np.any(blend):
        raise ValueError("Blend cannot be empty")
    coverage = np.zeros((height, width), dtype=bool)
    coverage[top:top + patch_height, left:left + patch_width] = True
    if np.any((blend != 0) & ~coverage):
        raise ValueError("Candidate must cover all nonzero blend pixels")
    result = original.copy()
    region = np.s_[top:top + patch_height, left:left + patch_width]
    alpha = blend[region].astype(np.uint32)[..., None]
    result[region] = ((original[region].astype(np.uint32) * (255 - alpha)
                      + candidate.astype(np.uint32) * alpha + 127) // 255).astype(np.uint8)
    if not comparison(original, result, boundary != 0)["preservation_pass"]:
        raise ValueError("In-memory preservation check failed")
    if hashes != [file_hash(path) for path in inputs]:
        raise ValueError("An input changed during processing; no output written")
    with output_path.open("xb") as stream:
        Image.fromarray(result).save(stream, format="PNG", **metadata)
    report = verify(master_path, output_path, boundary_path)
    report.update(
        inputs_unchanged=hashes == [file_hash(path) for path in inputs],
        candidate_sha256=hashes[1],
        blend_sha256=hashes[3] if blend_path else None,
        candidate_origin=[left, top], candidate_size=[patch_width, patch_height],
        coordinate_convention="decoded pixels; no EXIF transpose",
        color_matching="NOT_EVALUATED; no implicit conversion",
        method="integer masked channel blend; lossless PNG save and reopen",
    )
    report["preservation_pass"] &= report["inputs_unchanged"]
    with report_path.open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(report, stream, indent=2)
        stream.write("\n")
    if not report["preservation_pass"]:
        raise ValueError("Saved candidate failed preservation; reject output")
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    fit = commands.add_parser("prepare")
    for name in ("candidate", "output", "report"):
        fit.add_argument("--" + name, required=True, type=Path)
    fit.add_argument("--size", type=int, default=400)
    edit = commands.add_parser("compose")
    for name in ("master", "candidate", "boundary", "output", "report"):
        edit.add_argument("--" + name, required=True, type=Path)
    edit.add_argument("--blend", type=Path)
    edit.add_argument("--left", type=int, default=0)
    edit.add_argument("--top", type=int, default=0)
    check = commands.add_parser("verify")
    for name in ("master", "edited", "boundary", "report"):
        check.add_argument("--" + name, required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == "prepare":
            new_paths([args.candidate], [args.output, args.report])
            report = prepare(args.candidate, args.output, size=args.size)
            with args.report.open("x", encoding="utf-8", newline="\n") as stream:
                json.dump(report, stream, indent=2)
                stream.write("\n")
        elif args.command == "compose":
            report = compose(args.master, args.candidate, args.boundary, args.output,
                             args.report, blend_path=args.blend, origin=(args.left, args.top))
        else:
            new_paths([args.master, args.edited, args.boundary], [args.report])
            report = verify(args.master, args.edited, args.boundary)
            with args.report.open("x", encoding="utf-8", newline="\n") as stream:
                json.dump(report, stream, indent=2)
                stream.write("\n")
        print(json.dumps(report, indent=2))
        return 0 if args.command == "prepare" or report["preservation_pass"] else 2
    except (OSError, ValueError) as error:
        parser.exit(2, f"ERROR: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
