# Version 2 image-execution package — pending approval

## Scope and known failure

This is the second requested pose, not a retry of version 1. Version 1 used one generation and failed photographic review because its wall/hair join remained inconsistent after local corrections. Its original master was not changed or replaced. Do not claim that a wider crop solves that failure.

This proposal uses a wider 512 × 512 source crop and a new explicit hand-gesture reference. The goal is a bowed/downward-looking head with the image-left hand at the forehead/temple, elbow bent. The remaining seated body, outfit and image-right hand stay in place. Keep the nose, mouth and jaw visible enough for identity. This is a deliberate partial-coverage interpretation of “something similar” to the supplied hand position.

## Exact proposed references and transmissions

Send only these three files to the OpenAI image-editing tool, in this order, after package approval:

1. C:/Users/redio/Downloads/Larpy/outputs/variant-2-package/cafe-context.png — 512 × 512 source crop from Pose (33).jpg, box (112,150,624,662). Role: photographic master for body, outfit, café, lighting, camera and original pixels. The full original stays local.
2. C:/Users/redio/Downloads/ChatGPT Image Nov 12, 2026, 10_14_57 PM.png — complete 1536 × 1024 generated appearance sheet. Role: facial/hair identity and approved appearance only; no proof of unseen anatomy.
3. C:/Users/redio/Downloads/Larpy/outputs/variant-2-package/gesture-context.png — 400 × 400 crop, box (280,410,680,810), from the explicitly supplied hand-position attachment. Role: raised hand/forearm gesture only. The full 1060 × 1026 attachment stays local in ignored assets/hand-pose-reference.png.

The source attachment was supplied at a specific Temp path. Only that exact named attachment was copied; no Temp directory was browsed. All working copies and outputs are under Downloads/Larpy. No personal image binaries or overlays go to GitHub. No service retention guarantees are claimed. Hashes and exact polygons are in reviews/variant-2-inputs.json.

## Proposed editable boundary

Overlay: outputs/variant-2-package/proposed-boundary-overlay.png.
Orange: head/neck, including old and proposed silhouettes.
Blue: moved image-left hand/arm, necessary sleeve/contact folds, and small areas exposed by removing its old position.
Purple: overlap. Turquoise: a placement guide, not synthesized anatomy.

Hard mask: outputs/variant-2-package/combined-boundary.png.
Blend mask: outputs/variant-2-package/combined-blend.png.
The two component masks are head-boundary.png and arm-hand-boundary.png in that folder.

The union permits 49,772 pixels (6.89% of the 736 × 981 frame), protecting 672,244 pixels. The original image-right hand/arm, lower body, other clothing and café remain protected outside the union. Blending is confined inside the boundary. The larger region is necessary for the newly requested head/hand movement; it is not a silent expansion to conceal version 1's failure.

Exact original clothing folds in the moved sleeve cannot remain unchanged while the arm changes position. Preserve garment construction/materials and all protected folds elsewhere. Do not promise both an unchanged arm and a new hand position.

## Complete generation prompt

Edit Reference 1, the 512 × 512 café crop, as one photographic image with the same framing and camera perspective. Use Reference 2 only for the selected person’s facial and hair appearance. Use Reference 3 only for the raised-hand and bent-forearm gesture. Do not transfer its gray hoodie, hood, room, reclining body, legs, other hand, lighting or identity.

Keep the café subject seated in the original body position. Bow the head naturally toward the lap, turn it slightly toward image-right, and direct the eyes downward with a relaxed, neutral expression and natural head-to-body proportions. Adapt the selected appearance to that perspective rather than pasting a portrait angle. The generated appearance sheet does not establish unseen anatomy.

Raise the hand belonging to the image-left arm toward the forehead/temple, with a naturally bent elbow and relaxed extended fingers, similar to Reference 3. Let the hand partly obscure the side of the face while leaving the nose, mouth and jaw visible enough to retain identity. Keep the wrist and forearm anatomically plausible, with a natural thumb and five fingers. Do not stretch the arm to reach the head. Keep the image-right arm and hand in their original positions.

Preserve the selected appearance sheet’s recognizable facial proportions, short close-curled hair, eyebrows, nose, jaw, and supported moustache and chin hair. Do not inherit the original café subject’s earring or neck tattoo. Do not add accessories, exaggerated facial creases, forehead lines, brightened irises, drawn eyebrows or artificial skin texture.

Retain the burgundy quarter-zip top, white undershirt, loose black trousers and tan boots. Change only the raised arm’s necessary sleeve folds, hand contacts, local shadows, and the small garment or sofa areas exposed when the old hand/arm moves. Keep the garment’s design, seams, material and fit. Preserve the remaining body, clothes, sofa, table, floor, tiled wall and café composition.

Match the actual café lighting, exposure, softness, focus, contrast and face-scale detail. Keep visible wall tile edges and grout aligned with the source; reconstruct only the small areas exposed by head/arm movement. No duplicated grout, old-hair outline, warped tile lines, ghost hands or extra limbs. Do not hide errors with blur, darkness, sharpening, artificial grain, compression or reduced resolution.

Return a single photographic crop, not a collage or reference sheet, with no text or labels. Preserve surrounding context for alignment. The approved local masks and compositing method will enforce unchanged original pixels outside the permitted regions; this prompt alone cannot enforce that boundary.

## Verified preservation and execution method

- The master remains the original Pose (33).jpg, not any version-1 generation or composite.
- Verify all source/reference/mask hashes before transmission. One version-2 generation is proposed, no automatic retry.
- No image-tool hard mask, seed, model/quality choice or exact-size control is exposed. Local masks enforce acceptance boundaries; the prompt cannot.
- Candidate preparation uses the tested prepare command with size=512. Accept only opaque square output of at least 512 × 512; downsample the candidate only with Lanczos if needed. Reject wrong aspect, inadequate size, unexpected orientation or transparency.
- Check source context and wall/grout landmarks before compositing. Reject changed framing or body alignment. More context is a changed input, not evidence that geometry will be correct.
- Composite the prepared crop at origin (112,150) with the fixed union and interior blend. Save a new lossless 736 × 981 PNG. Reopen it and verify zero changed protected pixels and unchanged master bytes. ICC/EXIF are carried through where present.
- The current 21 synthetic tests remain applicable to the unchanged compositor. A real-file 512-crop dry run with these exact masks passed with zero changes anywhere; see reviews/variant-2-dry-run.json. This does not establish visual feasibility of the changed pose.
- Inspect identity; head size/angle/expression/anatomy; hair/jaw/neck/collar; moved hand/arm/wrist anatomy and actual shadows; protected clothing/environment; full-frame coherence, at matched full-frame and native boundary scale.
- If tile/hair seams, ghost limbs, weak likeness or other critical errors occur, reject the candidate. Do not repeat the failed version-1 wall-cloning sequence, enlarge the mask, blur defects or automatically regenerate.

## MYAISELF review

1. Most consequential issue: raising a hand to the face reduces identity visibility and changes the arm/sleeve geometry. Version 1 also showed that exact protected pixels can coexist with a visibly bad local join; more context alone is not a proven cure.
2. Corrected requirement: allow only the necessary head/arm/contact changes, leave recognizable facial features exposed, and independently reject all anatomy or photographic-integration failures. Treat this as a new requested-pose experiment, not evidence that version 1 is fixed.
3. READY for one explicitly approved bounded experiment within these known limits. No finished photographic result or likeness is guaranteed. This verdict does not authorize generation or transmissions.

## Approval sought

One second-version generation with the exact prompt and three named reference transmissions, candidate-only preparation, fixed-boundary compositing and verification. No retries, no changes to the other hand, no unrelated files, and no personal image upload to GitHub. Approval is currently pending.
