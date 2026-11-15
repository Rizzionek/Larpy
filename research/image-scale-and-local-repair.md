# Scene scale, local repairs and resource discipline

These findings come from the failed indoor-stair image work and the user's feedback. They are a retrospective and proposed safeguards, not a claim that a better pipeline was implemented or validated. The latest task was completed by the user themselves. The rejected standalone face-example generation component is excluded; this note does not supply its code, execution prompts or artifacts.

## MYAISELF — objection, correction, readiness

1. **Objection:** A close-up can show plausible facial anatomy while losing its scale, camera projection and position within the full body/scene. Carrying that image over unchanged, repeatedly shrinking/pasting it, or letting it replace another generated version caused the central failure. Better pixel-preservation numbers did not solve wrong proportions, incomplete outlines or unconvincing likeness.
2. **Correction:** Establish one full-frame composition and an untouched master first. Fix desired camera/framing, body height/stance, head size/location and reference roles in that coordinate system. Any close-up is a read-only inspection crop of that same version, not a new generation base or final. For an actual repair, retain the full-scene constraints and a complete allowed anatomical region; verify both visual fit and saved pixels. Keep source and version identities distinct. Use only a call budget explicitly within the task.
3. **Readiness:** READY to carry these safeguards into a newly authorized task, **not** to resume the closed image or promise perfect results. BLOCK image execution at fork startup until the user supplies a new task.

## What went wrong and why the checks were insufficient

| Observed failure | Implication |
| --- | --- |
| Head size carried from an isolated close-up into a full scene | Crop magnification is not a person's scene scale. Pixel width must be interpreted through the source-to-master transform. |
| Lowering head/shoulders to obtain a deeper lean made the whole figure look short | Pose, stature, head proportion and foot contacts are coupled. Do not solve one by silently changing another. |
| A later generated view/crop replaced another asset or acted as an implicit master | Identity of source, accepted regions, dimensions and version must be explicit; no overwrite or automatic promotion. |
| Tight masks missed old nose/brow fragments or clipped hair/ear/jaw/nape/collar | An exterior equality pass can coexist with visible missing pieces. Complete boundary/context inspection is mandatory. |
| Broad transfers restored misregistered rail/stringer fragments | A mask cannot repair camera/geometry registration. A coherent person can still be composited onto a broken contact/architecture. |
| Smooth coordinate warps had a positive Jacobian but bent straight architecture | No-foldover proves only an invertible local mapping, not realism or preservation. Background structures need independent constraints. |
| Background gradient joins used nearby skin/clothes as boundary values and created glow | Background-only joins must not import skin color or be used as a substitute for a valid clean plate/geometry. |
| Repeated small face resampling and repaired-edge transfers looked pixelated/corrupted | Keep the highest-quality source and avoid cumulative processing. One resize from original still cannot recreate missing detail or guarantee likeness. |
| Many iterations and repeated diagnostics consumed time/usage | Decide constraints and success criteria before a call; do not hide uncertainty behind a long sequence of edits or claim a limit permits automatic extra calls. |

## Proposed method for the next authorized task

- Select the actual untouched master and final full-frame resolution. Read the user's latest chosen asset directly; a file titled perfect or final is not proof of a completed repair.
- Inspect the actual source and agree on the intended composition through the supplied full-image reference. Record target head position/size and body/foot/rail anchors in master pixels. These are uncertain image-space constraints, not measured physical anatomy.
- Record each source's role: identity, chosen expression/view, outfit/material, camera/scene, or gesture. Adapt identity to the scene's projection. Do not substitute a studio camera or import an unrelated person's body/face.
- Keep a crop origin, crop dimensions, scale and placement transform whenever a local edit is used. For a master-to-crop mapping x_crop = s × (x_master − x_origin), the reverse placement is x_master = x_origin + x_crop / s; use the same convention for y. Native resolution alone does not establish the right scale.
- Use a separate covered guide for a rejected area and the original references. A rejected generation must not become the next generation base. A user's specifically accepted region can be a role-limited reference; that does not approve the entire image.
- Use local generation only when the allowed boundary, full anatomy, scene registration and native detail can support it. Keep face/neck/collar coherent. A whole-person render avoids some joins but cannot guarantee exact source scenery; do not silently trade away the user's preservation requirement.
- Keep all master and candidate versions distinct. Inspection crops must not overwrite the master, replace another image or acquire their own camera scale. Do not reintroduce the excluded generation component under another name.
- Before showing the result, inspect the full composition and native crop: likeness, target head/body proportion, complete jaw/ear/nape/collar, skin/hair detail, hands/rail/foot support, straight background lines, color/texture and edges. A large zoom exposes the native resolution; it is not additional evidence of real detail.
- Save/reopen lossless output and verify dimensions, source integrity and equality outside the allowed boundary. If a reference canvas was resized, report that explicitly; do not describe equality against that canvas as equality to the original unresampled photo.
- Treat the user's rejection as valid. If the method cannot satisfy the constraints within the remaining call limit, explain the specific conflict and ask only for the information or scope decision genuinely needed. Do not continue an expensive speculative loop.

## Evidence and limits

Pillow/NumPy/SciPy were available for local image-coordinate work and saved-image checks; no new face model or software installation was used. OpenCV and scikit-image were unavailable in this workspace. The GitHub connector could locate large portrait PNGs but returned empty bytes; authenticated GitHub CLI blob reads recovered them and checked their file identities. No new image media were uploaded.

The image tool was called with explicit reference roles; its current parameters did not expose a verified camera, pose, seed, physical-height solver or guaranteed output-resolution control. Prompting for a higher native size still returned 1086 × 1448 in the fresh full-body pass. Do not claim calibrated angles, unique perfect head proportions, guaranteed likeness, recovered lost detail or editing undetectability.

All proposed improvements remain proposals. No next task, new pipeline execution, extra model/agent, install, publication of personal media or restart of the closed task is implied.
