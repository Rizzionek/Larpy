# Image-execution package: café identity edit

Status: READY FOR USER REVIEW; NOT APPROVED. No generated candidate exists. Completing this package does not authorize generation or reference transmission.

## Exact selected references

1. Master: C:/Users/redio/Pictures/POSES/Pose (33).jpg — 736 x 981 RGB JPEG.
   SHA-256: 78561c3174209ee02768befbb1f394210d5e2bf5dbf8f4337acdf4e4ad9e7538.
   Role: café scene, upright right-facing head pose, body/hands, outfit, lighting, perspective and original pixels.
2. Identity: C:/Users/redio/Downloads/ChatGPT Image Nov 12, 2026, 10_14_57 PM.png — 1536 x 1024 RGB PNG.
   SHA-256: 7c45d0f66087f74d48437040e1348b15a85e1a50cdc99e68247a68f9c3851dab.
   Role: approved generated appearance sheet. Top-right profile is primary; top-middle neutral front guides proportions; lower-right three-quarter is supplementary. No studio lighting, shirt, background, texture or smile transfer. No unseen-anatomy certainty.
3. No additional angle reference, pose file, outfit file or identity photograph is selected.

## Exact proposed transmission

After explicit approval only, use the OpenAI image generation/editing tool available in this chat (image_gen), with exactly two references in this order:
1. C:/Users/redio/Downloads/Larpy/outputs/image-package/cafe-head-context.png — a 400 x 400 pixel crop from the master, box (160,140,560,540). SHA-256: 67df226df5a9e9011017f8b028132b62730e48210e4154eacfc5aecc980443f4. It includes the head, neck, shoulders and some upper-body/hand context. The full 736 x 981 master is not sent.
2. The complete selected 1536 x 1024 identity sheet identified above, including all six views.

These are personal image transmissions to the image tool. No personal images are uploaded to GitHub. No additional folders or images are transmitted. Service retention or hidden privacy controls are not claimed. Generation count authorized by package approval: one initial attempt; no automatic retries.

## Proposed editable boundary

Local approval overlay: outputs/image-package/editable-boundary-overlay.png, 736 x 981.
Hard mask: outputs/image-package/head-boundary.png, same dimensions, 0/255 only.
SHA-256: febbe44eb4037acc51d94552429ef9ebd96ec88485323657bf09df6089dcea50.
Blend: outputs/image-package/head-blend.png.
SHA-256: 10aa5e8cc4bb81b16c6d14afc5a0ec03a29331a47bb99d4beda4ff56349d0593.

The proposed polygon, in original decoded pixel coordinates, is:
(342,202), (388,196), (424,202), (449,218), (458,245), (459,269), (467,286), (459,296), (458,311), (444,327), (425,338), (424,349), (415,361), (399,371), (380,355), (363,338), (359,315), (344,298), (336,274), (332,244), (334,220).

It covers the old/intended head silhouettes, hair, ears, visible neck, immediate collar contact and small exposed tile area. It permits 16,715 pixels (about 2.3% of the frame) and protects 705,301 pixels. Blending stays inside it. No wrists, hands, main garment area or other scene region is included. No silent boundary expansion after approval.

The source earring and neck tattoo are inside the proposed head/neck edit and will not be inherited by the approved identity. The original hands and any existing marks outside the boundary remain protected.

## Complete generation prompt

Edit Reference 1, the café photograph’s square contextual crop, to replace only the original subject’s head identity using Reference 2, the selected six-view appearance sheet. Return one photographic crop with the same composition and framing, containing one person. Do not produce a collage, comparison, labels, or text.

Keep the café photograph’s existing upright head position, turn toward image-right, gaze direction, relaxed expression, head-to-body scale, neck connection, body pose, and camera perspective. Do not bow the head or turn it toward the camera. Adapt the selected identity to this exact source perspective rather than pasting an unchanged portrait.

Use the appearance sheet’s top-right right-facing view as the primary identity guide, the top-middle neutral front view for proportions, and the lower-right three-quarter view as supporting appearance information. Preserve its recognizable facial proportions, nose and jaw shape, eyebrows, short close-curled hairstyle, and reference-supported moustache and chin hair. The sheet is generated appearance guidance, not proof of unseen anatomy. Do not borrow its smile, studio background, black shirt, lighting, or skin texture.

Replace the source subject’s hair, face, ears, and necessary visible neck within the permitted head region. Do not carry the source subject’s earring or neck tattoo into the replacement identity. Reconstruct only the small wall area exposed by the shorter hairstyle, matching adjacent tile tone, grout alignment, and local illumination. Keep the jaw, neck, white undershirt, and burgundy collar contact natural; retain the original garment construction.

Preserve the burgundy quarter-zip top, white undershirt, black loose trousers, tan boots, both arms, both hands and their positions, wrists, and the original café. Match the source’s warm indoor lighting, shadow softness, exposure, focus, color response, contrast, and detail appropriate to this small face in the full photograph. Do not apply the appearance sheet’s studio lighting or make the skin unnaturally bright.

Avoid invented facial creases, forehead lines, brightened irises, drawn-looking eyebrows, exaggerated pores, artificial sharpening, added grain, ornamental fabric patterns, or an illustrated appearance. Do not use blur, darkness, compression, or lower resolution to conceal errors. Do not change wrist skin, hand anatomy, clothing, or surrounding scene in this operation.

Preservation outside the approved boundary will be enforced by local compositing onto the immutable original, not by this prompt.

## Verified local method and exact execution sequence

1. Before any transmission, confirm the original, identity, crop, hard-mask and blend-mask hashes match this package. Stop if they differ.
2. After package approval, make one image-tool call with the exact prompt and two references above. Request a photographic edit; no model/seed/quality/exact-size controls are assumed.
3. Save the returned candidate locally under ignored outputs/. Inspect the crop framing and head geometry. Do not display a failed raw model output as a successful final edit.
4. Use the tested prepare command on the candidate only. An opaque square output of at least 400 x 400 may be downsampled to 400 x 400 with Lanczos. Exact-size input retains its decoded values. Opaque RGBA may become RGB by removing its fully opaque alpha. Non-square, undersized, transparent or unexpectedly oriented candidates fail; no automatic retry.
5. Check that fixed collar/shoulder/tile landmarks still align with the source crop. Resizing cannot repair a changed camera view or a displaced body; reject such a candidate.
6. Composite the prepared crop at left=160, top=140 onto the immutable original using the fixed hard/blend masks. Save a new 736 x 981 lossless PNG. Original pixels outside the boundary are copied directly. Carry through original ICC/EXIF metadata when present; do not recolor or resample the master.
7. Reopen and verify zero changed protected pixels, original dimensions/mode, and unchanged original source bytes. Record hashes and results.
8. Inspect all six visual categories independently at matched full-frame scale and native boundary scale. Color/lighting resemblance and anatomy are visual checks, not guarantees of the numeric method. Critical failure rejects the candidate and leaves the original as master.

The command-line interface and 21 synthetic tests are in src/. The actual-master dry run is recorded in reviews/preservation-dry-run.json. That round trip changed no decoded source pixels anywhere. Candidate preparation and compositing tests include nonzero bounded edits, malformed inputs, protection against overwrites, EXIF handling and tamper detection.

## MYAISELF independent review

1. Most consequential objection: the generated appearance sheet can still produce an unconvincing face, and a technically perfect mask cannot establish natural hair, ear, neck, wall-shadow or collar integration.
2. Corrected requirement: preserve the selected master’s right-facing pose; judge likeness only against the approved sheet without pretending it proves unseen anatomy. Reject geometric drift, poor integration or implausible skin/hand relationships even if protected pixels pass. Do not widen the region or retry automatically.
3. READY for this one bounded attempt, subject to explicit user approval of both generation and the two named reference transmissions. This verdict is not image approval and does not promise a successful result.

## Approval scope

Pending explicit user approval. Approval covers one initial generation, the two exact reference transmissions, candidate-only size normalization described above, local bounded compositing and verification. It does not cover wrist edits, full-frame reconstruction, additional references, personal image uploads to GitHub, or automatic retries.
