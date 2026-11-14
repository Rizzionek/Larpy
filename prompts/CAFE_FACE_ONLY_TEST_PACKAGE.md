# Café face-only prompt test — 2026-11-14

Execution update: the user later said “now generate your own”. One native test was generated. Its output, inspection and unverified preservation limits are recorded in [cafe-face-only-test-1.json](../reviews/cafe-face-only-test-1.json). The preparation record below describes the earlier prompt-only stage.


The user supplied a view of Pose (33).jpg and requested a saved prompt plus the images to attach. This turn prepares a prompt/reference package only. No image edit, generation or image-service transmission has been requested for this stage.

## Reference order

1. **Pose (33).jpg** — use the complete original café photo from the user's latest message. Historical Windows path: `C:/Users/redio/Pictures/POSES/Pose (33).jpg`. The image is visible in the conversation, but the original file bytes are not present in the current cloud workspace. Do not pretend that the Windows path provides cloud access. The old manifest records 736 × 981 and SHA-256 `78561c3174209ee02768befbb1f394210d5e2bf5dbf8f4337acdf4e4ad9e7538`; those bytes were not reverified in this turn. Attach the user's original file as Image 1.
2. **images/sheet-fixed.png** — complete multi-view identity reference, already versioned. The scene determines facial projection; the sheet supplies appearance evidence.
3. **images/front-neutral.png** — complete neutral portrait for supporting identity detail, already versioned. Its studio orientation/lighting does not control the output. The standalone smile is unnecessary for this neutral scene test.

Copy the prompt from [cafe-face-only-pose-test.txt](cafe-face-only-pose-test.txt). The local reference ZIP includes this exact prompt and byte-exact copies of Images 2 and 3. It does not contain Image 1; add the original café photo from the user's message.

## Required behavior learned from this clarification

For a scene edit, the photographic master controls head turn/tilt, gaze, scale, camera projection, pose, outfit and environment. Adapt identity features to that projection. Do not transfer a sheet pose, interpret a literal 180° instruction, or rotate/paste a flat portrait. The earlier direct portrait transfers were a sheet-assembly operation; they are not the scene-edit method.

The latest **face-only** scope supersedes older café prompts permitting hair, ears, neck, tattoo/earring removal, hands or pose changes. Preserve those source elements. Allow only facial-feature/skin editing and tight blending inside the agreed facial boundary. A face-only result cannot promise a full-head identity replacement while those elements remain fixed.

## Preservation and execution status

The prompt describes the desired result; it does not technically enforce pixel equality. An actual edit needs the original file, a reviewed facial mask, an enforceable compositing method and post-edit checks. No mask was fabricated from the conversation preview, no original-byte preservation was claimed, and no image was generated. READY applies to this saved prompt package only.

## MYAISELF

1. **Objection:** copying a sheet angle can conflict with the source person's head/body/gaze; a prompt alone also cannot prove exterior pixel preservation.
2. **Correction:** use Image 1 as sole pose/projection authority, Images 2–3 for facial identity, preserve hair/ears/neck/outfit, and verify a bounded face edit separately from likeness during execution.
3. **READY for the prompt test.** The current request is to save and present the prompt/references. Generation and a verified final composite have not occurred.

This package is text and existing approved identity images. The newly supplied café photo is not approved for GitHub publication by the previous four-image allowlist and has not been uploaded there.
