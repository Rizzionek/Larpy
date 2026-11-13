"""Synthetic tests of preservation; no personal identity edit or model calls."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest import mock

import numpy as np
from PIL import Image

from bounded_composite import compose, main, prepare, verify


class PreservationTests(unittest.TestCase):
    def setUp(self):
        outputs = Path(__file__).resolve().parents[1] / "outputs"
        outputs.mkdir(exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(prefix="synthetic-", dir=outputs)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.original = np.random.default_rng(84).integers(0, 256, (20, 24, 3), dtype=np.uint8)
        self.boundary = np.zeros((20, 24), dtype=np.uint8)
        self.boundary[4:15, 6:17] = 255
        self.boundary[4:7, 6:9] = 0
        self.master = self.save("master.png", self.original)
        self.candidate = self.save("candidate.png", np.full_like(self.original, 237))
        self.mask = self.save("boundary.png", self.boundary)
        self.output = self.root / "result.png"
        self.report = self.root / "report.json"

    def save(self, name, values):
        path = self.root / name
        Image.fromarray(values).save(path)
        return path

    def run_compose(self, **changes):
        kwargs = dict(master_path=self.master, candidate_path=self.candidate,
                      boundary_path=self.mask, output_path=self.output, report_path=self.report)
        kwargs.update(changes)
        return compose(**kwargs)

    def test_protected_pixels_and_original_bytes(self):
        before = hashlib.sha256(self.master.read_bytes()).hexdigest()
        report = self.run_compose()
        with Image.open(self.output) as image:
            result = np.array(image)
            self.assertEqual(image.size, (24, 20))
        np.testing.assert_array_equal(result[self.boundary == 0], self.original[self.boundary == 0])
        self.assertTrue(np.all(result[self.boundary != 0] == 237))
        self.assertEqual(before, hashlib.sha256(self.master.read_bytes()).hexdigest())
        self.assertTrue(report["inputs_unchanged"])
        self.assertEqual(report["outside_changed_pixels"], 0)
        self.assertEqual(report["inside_changed_pixels"], 112)
        self.assertEqual(report["visual_acceptance"], "NOT_EVALUATED")

    def test_interior_blending(self):
        blend = np.where(self.boundary, 128, 0).astype(np.uint8)
        self.run_compose(blend_path=self.save("blend.png", blend))
        with Image.open(self.output) as image:
            result = np.array(image)
        point = (10, 12)
        expected = np.rint(self.original[point].astype(float)*(127/255) + 237*(128/255))
        np.testing.assert_array_equal(result[point], expected.astype(np.uint8))
        np.testing.assert_array_equal(result[0, 0], self.original[0, 0])

    def test_blend_outside_boundary_rejected(self):
        blend = self.boundary.copy()
        blend[0, 0] = 1
        with self.assertRaisesRegex(ValueError, "outside"):
            self.run_compose(blend_path=self.save("invalid.png", blend))
        self.assertFalse(self.output.exists())
        self.assertFalse(self.report.exists())

    def test_exact_local_patch(self):
        patch = self.save("patch.png", np.full((11, 11, 3), 19, dtype=np.uint8))
        self.run_compose(candidate_path=patch, origin=(6, 4))
        with Image.open(self.output) as image:
            result = np.array(image)
        self.assertTrue(np.all(result[self.boundary != 0] == 19))
        np.testing.assert_array_equal(result[self.boundary == 0], self.original[self.boundary == 0])

    def test_patch_coverage(self):
        patch = self.save("patch.png", np.zeros((3, 3, 3), dtype=np.uint8))
        with self.assertRaisesRegex(ValueError, "cover"):
            self.run_compose(candidate_path=patch, origin=(6, 4))

    def test_out_of_frame_placement(self):
        with self.assertRaisesRegex(ValueError, "placement"):
            self.run_compose(origin=(1, 0))

    def test_bad_mask_size_mode_and_values(self):
        for name, values in (("small", np.zeros((2, 3), dtype=np.uint8)),
                             ("rgb", np.zeros((20, 24, 3), dtype=np.uint8)),
                             ("nonbinary", np.where(self.boundary, 128, 0).astype(np.uint8))):
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.run_compose(boundary_path=self.save(name+".png", values))
        self.assertFalse(self.output.exists())

    def test_empty_and_full_boundaries(self):
        for value in (0, 255):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "protect some"):
                self.run_compose(boundary_path=self.save(str(value)+".png", np.full((20,24),value,dtype=np.uint8)))

    def test_empty_blend(self):
        with self.assertRaisesRegex(ValueError, "empty"):
            self.run_compose(blend_path=self.save("empty.png", np.zeros((20,24),dtype=np.uint8)))

    def test_mode_mismatch_and_unsupported_master(self):
        rgba = self.save("rgba.png", np.zeros((20,24,4),dtype=np.uint8))
        with self.assertRaisesRegex(ValueError, "Candidate mode"):
            self.run_compose(candidate_path=rgba)
        with self.assertRaisesRegex(ValueError, "RGB"):
            self.run_compose(master_path=self.mask)

    def test_rgba_exif_without_transpose(self):
        rgba = np.dstack([self.original, np.full((20,24),255,dtype=np.uint8)])
        source = self.root / "rgba-master.png"
        exif = Image.Exif()
        exif[274] = 6
        Image.fromarray(rgba).save(source, exif=exif)
        candidate = self.save("rgba-candidate.png", np.full_like(rgba, 200))
        self.run_compose(master_path=source, candidate_path=candidate)
        with Image.open(self.output) as image:
            self.assertEqual(image.size, (24,20))
            self.assertEqual(image.mode, "RGBA")
            self.assertEqual(image.getexif()[274], 6)
            np.testing.assert_array_equal(np.array(image)[0,0],rgba[0,0])

    def test_overwrite_and_alias_rejection(self):
        before = self.master.read_bytes()
        for changes in ({"output_path":self.master},{"report_path":self.master},{"report_path":self.output}):
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.run_compose(**changes)
        self.assertEqual(before,self.master.read_bytes())
        self.output.write_text("keep me")
        with self.assertRaisesRegex(ValueError,"overwrite"):
            self.run_compose()
        self.assertEqual(self.output.read_text(),"keep me")

    def test_lossy_output_rejected(self):
        with self.assertRaisesRegex(ValueError,"lossless"):
            self.run_compose(output_path=self.root/"export.jpg")

    def test_protected_pixel_tamper_detection(self):
        changed=self.original.copy()
        changed[0,0,0] ^= 1
        report=verify(self.master,self.save("tampered.png",changed),self.mask)
        self.assertFalse(report["preservation_pass"])
        self.assertEqual(report["outside_changed_pixels"],1)

    def test_verify_dimensions_and_mode(self):
        for name, values in (("small",self.original[:10]),("rgba",np.zeros((20,24,4),dtype=np.uint8))):
            with self.subTest(name=name), self.assertRaises(ValueError):
                verify(self.master,self.save(name+".png",values),self.mask)

    def test_separate_regions_final_union(self):
        self.run_compose()
        wrist=np.zeros((20,24),dtype=np.uint8)
        wrist[16:18,3:5]=255
        wrist_path=self.save("wrist.png",wrist)
        final=self.root/"final.png"
        self.run_compose(master_path=self.output,boundary_path=wrist_path,
                         output_path=final,report_path=self.root/"second.json")
        union=self.save("union.png",self.boundary|wrist)
        self.assertTrue(verify(self.master,final,union)["preservation_pass"])
        self.assertFalse(verify(self.master,final,wrist_path)["preservation_pass"])

    def test_verify_cli_failure(self):
        changed=self.original.copy()
        changed[0,0,0] ^= 1
        path=self.save("tampered.png",changed)
        with mock.patch("builtins.print"):
            result=main(["verify","--master",str(self.master),"--edited",str(path),
                         "--boundary",str(self.mask),"--report",str(self.report)])
        self.assertEqual(result,2)
        self.assertFalse(json.loads(self.report.read_text())["preservation_pass"])


    def test_prepare_downsamples_candidate_only(self):
        candidate = self.save("large.png", np.full((800,800,3),93,dtype=np.uint8))
        source_bytes = candidate.read_bytes()
        report = prepare(candidate, self.output)
        with Image.open(self.output) as image:
            self.assertEqual(image.size,(400,400))
            self.assertTrue(np.all(np.array(image)==93))
        self.assertEqual(candidate.read_bytes(),source_bytes)
        self.assertTrue(report["resized_candidate_only"])

    def test_prepare_exact_size_preserves_decoded_values(self):
        values = np.random.default_rng(2).integers(0,256,(400,400,3),dtype=np.uint8)
        report = prepare(self.save("exact.png",values),self.output)
        with Image.open(self.output) as image:
            np.testing.assert_array_equal(np.array(image),values)
        self.assertFalse(report["resized_candidate_only"])

    def test_prepare_rejects_wrong_framing_and_small_output(self):
        for name,shape in (("wide",(400,500,3)),("small",(200,200,3))):
            with self.subTest(name=name),self.assertRaisesRegex(ValueError,"square framing"):
                prepare(self.save(name+".png",np.zeros(shape,dtype=np.uint8)),self.output)
        self.assertFalse(self.output.exists())

    def test_prepare_opaque_alpha_only(self):
        rgba=np.full((400,400,4),80,dtype=np.uint8)
        rgba[:,:,3]=255
        report=prepare(self.save("opaque.png",rgba),self.output)
        with Image.open(self.output) as image:
            self.assertEqual(image.mode,"RGB")
            self.assertTrue(np.all(np.array(image)==80))
        self.assertTrue(report["removed_opaque_alpha"])
        rgba[0,0,3]=0
        with self.assertRaisesRegex(ValueError,"Transparent"):
            prepare(self.save("transparent.png",rgba),self.root/"rejected.png")


if __name__ == "__main__":
    unittest.main()
