# Original-source eye/profile correction — final review

The new ZIP contained exactly one JPG and no instruction documents. Pose (33).jpg is 736 × 981 RGB, EXIF orientation 1, and its SHA-256 exactly matches the historical original: 78561c3174209ee02768befbb1f394210d5e2bf5dbf8f4337acdf4e4ad9e7538. This resolved the missing-input condition for the user's already-authorized eye/profile and source-texture correction.

One image-tool call used the full original JPG, previous cosmetic café image (appearance guidance only), fixed identity sheet and neutral portrait. The native candidate was 1086 × 1448. Its aspect ratio matched the original within rounding; only the candidate was uniformly resampled to 736 × 981. The original was never resized. Existing bounded_composite.py copied only the reviewed head/neck and wrist-ink regions onto the immutable source, saved lossless PNG, reopened and verified the result. The real-source no-change dry run passed before generation.

Final preservation PASS: original 736 × 981 RGB dimensions, source/reference hashes unchanged, 704,699 protected pixels and zero changed pixels outside the 17,317-pixel boundary. The original source textures outside the edit are actual source pixels, rather than generated fabric, booth, table, wall or floor. No global sharpening, smoothing or new JPEG compression was applied.

Full frame, native head/hand and nearest-neighbor diagnostic enlargements were inspected. The visible eye has a dark iris/pupil region with source-directed gaze; its small size and near-profile occlusion limit independent iris detail. The upper-lip/midface profile remains coherent with the head/neck; apparent maxillary position is not a skeletal measurement. Shorter close-curled hair and tattoo/earring removal were carried forward. No visible ink/stud, ghost-hair edge, hard blend seam, broken grout or obvious anatomy defect was observed in inspected areas. User recognition/profile preference remains pending.

## MYAISELF

1. Objection: a native generated scene or global sharpening would not restore original texture; tiny near-profile eyes and apparent maxillary projection also do not establish high-resolution detail or bone position.
2. Correction: use the verified original as immutable master, refine supported eye/profile appearance at the source angle, retain prior cosmetic preferences, resample only the candidate and locally composite with actual exterior-pixel verification.
3. READY for user review. The current output uses original source pixels outside the reviewed edit and keeps original dimensions; visual likeness and profile preference still require the user's assessment. No automatic retry is authorized.

Final image: outputs/cafe-original-eyes-profile/cafe-original-restored.png.
Source/input/preservation/generation evidence: reviews/cafe-original-eyes-profile-*.json.

## User assessment after presentation

The user rated this test **50/50**: original-source detail looks natural, but the face is not right and the mismatch is hard for them to describe. This supersedes the pending user-review status: preservation passed, while facial likeness is not approved. Do not use the result as an accepted sole identity authority.

The next task will be a new image for a post/story. Proactively identify useful source-file/quality/preservation options and tools early; the user should not have to request ideas or supply anatomical terminology. ZIP preserves existing file bytes, not lost photographic detail. Confirm the shared quality standard and wait for the user to choose the next image; do not continue generating the café test.
