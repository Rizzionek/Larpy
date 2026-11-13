# User-selected six-frame portrait and sheet package

Execution is authorized by the user's explicit request to generate both outputs, revised by the latest instruction to retain the three lower views with hair/eye changes only. This replaces the earlier four-frame proposal. No additional approval is inferred for retries or cafe editing.

## Actual transmission update after input validation

The tool rejected the initial two requests because referenced_image_paths accepts at most five files. No images were returned. The cause is known; the concrete correction is reference packaging, not an unchanged rerun or another image-quality attempt.

The actual sheet transmission will be the full original sheet plus the three paired full-resolution reference panels (4 files). The actual standalone transmission will be those three paired panels (3 files). Each panel has two complete 480x854 source frames pasted without resizing, crop, recoloring or retouching, with labels outside their pixels. Decoded equality of each pasted region to its extracted original was verified. No extra image or personal information was added. The frames' roles/authority are unchanged. File paths/hashes are in reviews/selected-six-revision-inputs.json. The prompts were updated to map panel A/B to the six logical references. The original 7-file/6-file transmission proposal below is superseded.

## Original references and transmissions (packaging superseded above)

Sheet master: C:\Users\redio\Downloads\ChatGPT Image Nov 12, 2026, 10_14_57 PM.png (1536 x 1024), SHA-256 7c45d0f66087f74d48437040e1348b15a85e1a50cdc99e68247a68f9c3851dab. It governs layout/style and the three approved bottom faces, not the changed top-row identity.

The exact real identity references, in user-selected order:
1. C:\Users\redio\Downloads\Larpy\assets\identity-video-5\frames\04-frame_0-02_27f.jpeg — Smiling front: open eyes, smile and identity (480 x 854; full original frame).
2. C:\Users\redio\Downloads\Larpy\assets\identity-video-5\frames\01-frame_0-01_38f.jpeg — Relaxed front with closed eyes: proportions, brow and hairline (480 x 854; full original frame).
3. C:\Users\redio\Downloads\Larpy\assets\identity-video-5\frames\15-frame_0-22_21f.jpeg — Near left-facing profile: neutral silhouette and haircut (480 x 854; full original frame).
4. C:\Users\redio\Downloads\Larpy\assets\identity-video-5\frames\17-frame_0-24_27f.jpeg — Left-facing softer profile: supporting silhouette (480 x 854; full original frame).
5. C:\Users\redio\Downloads\Larpy\assets\identity-video-5\frames\22-frame_0-30_7f.jpeg — Left-facing smile profile: ear, chin and haircut (480 x 854; full original frame).
6. C:\Users\redio\Downloads\Larpy\assets\identity-video-5\frames\18-frame_0-24_29f.jpeg — Left-facing softer profile: supporting silhouette (480 x 854; full original frame).

One sheet call sends the full master and these six full frames to the built-in OpenAI image editing service (7 images). One standalone-portrait call sends only the same six full frames (6 images), with the old sheet's gray/black/soft-light style described in text. No ZIP, other frame, cafe image, browser, provider API, credential or image upload to GitHub is included. Service retention and hidden privacy settings are not claimed.

## Boundary and enforced method

Master dimensions remain 1536 x 1024. Original-size boundary overlay: outputs/selected-six-revision/sheet-boundary-overlay.png. Binary hard mask and separate generation/iris masks are beside it. Top heads/neck contact polygons have a four-pixel silhouette margin; lower-row masks cover hair/taper and tiny iris regions only. Permit 326277 pixels; protect 1246587.

Model instructions request preservation but cannot enforce it. Generate an aligned full-sheet candidate, inspect registration, and if aspect/landmarks match normalize only the candidate to the master grid. Composite permitted generation pixels with the already tested offline utility. Correct lower iris tone locally from the original pixels within iris ellipses, preserving eye shape/gaze. Save a new lossless full-sized PNG and verify decoded equality everywhere outside the union boundary. Blending stays inside the hard boundary. A real-source no-change dry run passed; it does not prove candidate alignment or photographic success. If alignment or seams fail, reject the candidate rather than change protected faces or silently widen the mask.

Standalone portrait: whole new canvas may be generated. No protected background or outside-boundary claim applies; source images remain immutable. Exact tool dimensions, masks, model, seed or quality settings are not exposed or promised.

## Actual sheet prompt

~~~~text
REFERENCE PACKAGING UPDATE: There are FOUR supplied files, not seven. File 1 is the sheet to edit. File 2 contains two original full-resolution real frames: A/left = frame_0:02_27f.jpeg (smiling front), B/right = frame_0:01_38f.jpeg (relaxed closed-eye front). File 3 contains A/left = frame_0:22_21f.jpeg and B/right = frame_0:24_27f.jpeg (image-left profiles). File 4 contains A/left = frame_0:30_7f.jpeg (smiling left profile) and B/right = frame_0:24_29f.jpeg (left profile). Each paired file is a reference atlas only; do not reproduce these paired layouts or labels. Every source frame is included without resizing or retouching. In the original specification below, logical References 2–7 mean these six individual frames in exactly that pair order, not six separately attached files. Reference 1 still means the sheet master.

Edit Reference 1, the existing six-view portrait sheet. Preserve its exact two-row, three-column layout, head placements, gray studio background, black crew-neck top, soft photographic lighting, white gutters, labels and footer. Return the same complete sheet composition, with no new panels, cropping or restyling.

REFERENCES AND AUTHORITY
Reference 1 is the edit master. Its BOTTOM row is specifically approved: lower-left LEFT THREE-QUARTER, lower-middle FRONT SMILE, and lower-right RIGHT THREE-QUARTER. Keep those three faces, expressions, head angles, eyes' positions, nose, mouth, jaw, ears, necks and clothing unchanged. The only permitted changes in those three bottom portraits are the hairstyle/hairline/taper and the excessive brightness/color of the irises. Do not replace or reinterpret their facial identity.
References 2–7 are the user's exact selected REAL video frames, in order:
2. frame_0:02_27f.jpeg — smiling front view: open-eye, brow, smile and actual identity evidence.
3. frame_0:01_38f.jpeg — relaxed front view with eyes closed: face proportions, relaxed brow, forehead, lips, hairline and neutral anatomy; not an open-eye reference.
4. frame_0:22_21f.jpeg — near image-left-facing profile: real haircut, nose/chin/jaw/ear relationship.
5. frame_0:24_27f.jpeg — image-left-facing profile, softer motion frame: supporting silhouette only, not microscopic detail.
6. frame_0:30_7f.jpeg — smiling image-left profile: haircut, ear, chin and expression support; do not transfer the smile to neutral views.
7. frame_0:24_29f.jpeg — another image-left-facing profile: supporting silhouette only.
These real frames establish actual appearance. Do not mirror one half of a face or treat repeated same-side frames as evidence of the unseen opposite anatomy. Opposite-facing/neutral open-eyed views require restrained interpretation, not invented certainty.

TOP ROW: REPLACE THE THREE HEAD IDENTITIES
Replace the TOP-LEFT left-facing head, TOP-CENTER front head and TOP-RIGHT right-facing head according to References 2–7. Keep their existing poses, framing and natural head-to-body scale. Rebuild the facial likeness and hair from the real frames; do not retain the old top-row synthetic facial proportions or paste the smiling/closed-eye frame unchanged. Keep the top-center view near-frontal, relaxed, eyes naturally open, mouth closed, brows relaxed. Top side views stay neutral and face the original labeled directions.
Retain reference-supported face width/length, eye spacing and shape, brows, nose projection, lip shape, jaw, chin, complexion, sparse moustache and small chin facial-hair patch. Do not beautify, age, sharpen the jaw, sculpt deeply hollow cheeks, add a dense beard or standardize the face into a generic ideal.

HAIR IN ALL SIX VIEWS
Use the actual short textured crop, natural hairline/temple shape and tapered sides visible in the real frames. Keep hair short and believable rather than copying the longer, puffier curl mass from the old sheet. Adapt the hairline and side taper to each head angle. In the BOTTOM row, fit the hair to the unchanged existing face/skull placement; do not shift the forehead, brows, ears, face, head angle or skin to fit the hair. Avoid painted razor-sharp edges or a drawn-on hairline.

EYES, FACE AND SKIN
Eyes must look naturally dark brown under this lighting, with ordinary small catchlights. No glowing amber, orange or luminous brown irises, enlarged irises, whitened eyes or changed eyelid positions. In the bottom row correct iris tone only; preserve the approved gaze and eye geometry.
Preserve small natural left/right differences supported by the references; no perfect mirrored symmetry and no invented asymmetry. Forehead lines in the changed top views should be faint, not emphasized or invented. Cheek hollows should be mild, consistent with the real footage, not carved or strongly contour-lit. Preserve realistic skin without plastic smoothing, invented pores, drawn eyebrows, crunchy sharpening, added grain, artificial creases or an illustrated appearance.

Preserve all original material/background/garment detail and the bottom-row facial skin, expressions and anatomy outside the specifically permitted hair/iris corrections. Do not make the six faces equally symmetrical or uniformly retouched. Match the original sheet's photographic softness and lighting. Output one complete six-view sheet. Local bounded compositing will enforce protected original pixels; this prompt alone does not enforce that boundary.
~~~~

## Actual standalone prompt

~~~~text
REFERENCE PACKAGING UPDATE: There are THREE supplied files. Each is a two-image atlas of full, unaltered real frames. File 1: A/left = frame_0:02_27f.jpeg (smiling front), B/right = frame_0:01_38f.jpeg (relaxed closed-eye front). File 2: A/left = frame_0:22_21f.jpeg and B/right = frame_0:24_27f.jpeg (left-facing profiles). File 3: A/left = frame_0:30_7f.jpeg (smiling profile), B/right = frame_0:24_29f.jpeg (left-facing profile). In the specification below, logical References 1–6 refer to those six individual frames in exactly that order. The paired layout/labels are for reference identification only: output one portrait, not a grid. No source-image pixels were resized or retouched.

Create one high-quality realistic head-and-shoulders photographic portrait of the SAME PERSON in the six supplied real video frames. Use only these real frames as identity evidence; no earlier generated face is an identity reference for this portrait.

Reference 1: frame_0:02_27f.jpeg — smiling frontal view, actual open eyes, brows, mouth and identity.
Reference 2: frame_0:01_38f.jpeg — relaxed frontal view with eyes closed, actual relaxed facial proportions, forehead, lips and hairline. Do not copy closed eyes into the result.
Reference 3: frame_0:22_21f.jpeg — near image-left profile, haircut, ear, nose, jaw and chin support.
Reference 4: frame_0:24_27f.jpeg — softer image-left profile; supporting silhouette only.
Reference 5: frame_0:30_7f.jpeg — smiling image-left profile, actual haircut/chin/ear and expression support.
Reference 6: frame_0:24_29f.jpeg — supporting image-left profile, not extra unseen-side anatomy evidence.

Use the presentation style of the previous six-view portraits as described here: neutral gray studio background, plain black crew-neck shirt, soft even light, gentle shadows, natural exposure/color and restrained photographic detail. Create one vertical portrait, NOT a grid or contact sheet. Keep all hair and the chin visible, with natural head-to-shoulder proportions and comfortable camera perspective. Near-frontal pose, eye-level gaze, relaxed brows, eyes naturally open and a relaxed closed mouth. Infer a neutral open-eyed expression conservatively from the smiling open-eye and relaxed closed-eye references; do not enlarge the eyes or raise the brows to copy the smile.

Preserve this person's actual facial proportions, forehead height, brows, eyelid shape/spacing, nose width/projection, lips, jaw and chin. Keep the actual short textured crop, natural hairline, temple shape and tapered sides, sparse moustache and chin facial-hair patch. Do not import the earlier generated face or puffier hairstyle, add a dense beard, idealize the jaw or reshape the person into a generic portrait.

Keep the small natural facial asymmetries supported by the footage, especially subtle differences in brows, eyelids and mouth corners. Do not mirror face halves or invent unevenness. Keep eyes naturally dark brown with small ordinary catchlights, without glowing amber/orange irises or brightened sclera. Match the reference-supported complexion with a natural white balance, without bleaching the skin.

Keep forehead lines faint and unobtrusive, consistent with relaxed views; do not deepen or invent creases. Render cheek hollows lightly, retaining slender anatomy without sculpted concavities, dark contouring or artificial fullness. Preserve ordinary skin variation with detail appropriate to the modest-resolution video references. No invented hyper-detailed pores, plastic smoothing, beauty filter, added grain, dramatic contrast, crunchy sharpening or illustrated texture. Do not hide anatomy/likeness problems with blur or darkness.

Return one convincing natural photograph of this specific person, without captions, watermarks or panels. The result is a generated interpretation, not recovered high-resolution source detail or a guarantee of exact likeness. Make one initial portrait only; no automatic variants.
~~~~

## Review, acceptance and stop

Inspect actual likeness/proportions, head pose/anatomy, hairline/ear boundaries, dark natural irises, subtle forehead lines and cheeks, natural asymmetry, unchanged bottom faces outside permitted hair/iris areas, protected-pixel equality, six-panel coherence and standalone realism. Compare references at matched face scale and edited boundaries at native scale. No perfect likeness or unseen-side anatomy is guaranteed. A critical failure rejects that candidate; no automatic reruns.

MYAISELF: (1) Keeping the three liked lower synthetic faces while rebuilding the upper faces may leave an identity mismatch; repeated same-side frames and a closed-eye front do not prove the unseen side or neutral eye shape. (2) Honor the user's lower-view preservation choice, use real evidence for changed views and haircut, label inference and reject inconsistency rather than invent certainty. Use local compositing and iris-tone correction to enforce preservation; fail if registration/seams do not work. (3) READY for these two authorized initial operations within these limits; visual acceptance remains pending.
