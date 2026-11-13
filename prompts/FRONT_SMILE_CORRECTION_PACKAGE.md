# Front-smile correction: one user-requested operation

Edit only the second generated image, the standalone portrait. The sheet and all other images stay as they are. User selected the archive's smile example; use frame_0:02_27f.jpeg for the natural smile and the approved FRONT SMILE crop for face continuity. The prior request to add deliberate asymmetry is withdrawn; keep ordinary source-supported variation. The cause of the prior likeness mismatch remains unknown.

## Exact references/transmission

One built-in OpenAI image-tool call with the following four complete files, in order. The second file is explicitly a crop; the other three are full files. No archive, other reference, cafe image, browser/plugin, provider API or personal image upload to GitHub. Hidden service settings/retention are not claimed.

1. C:\Users\redio\Downloads\Larpy\outputs\selected-six-revision\portrait-raw.png — Portrait to correct; master for composition, lighting and protected pixels. Dimensions: [1086, 1448]; SHA-256: 965fa8d7c41f975bebc30708b5dbfe8ce57f338cdffc4e783db030b93ce08831.

2. C:\Users\redio\Downloads\Larpy\outputs\selected-six-revision\approved-front-smile-reference.png — Approved bottom-middle front-smile crop, box (518,497,1018,945) from the old 1536x1024 sheet; face proportions/continuity. Dimensions: [500, 448]; SHA-256: 9ebef8f80bbf1a0d11f8d3b64c64a9deb4b2373c7da48c4367c839ce59a0c1ac.

3. C:\Users\redio\Downloads\Larpy\assets\identity-video-5\frames\04-frame_0-02_27f.jpeg — Real selected smiling front archive frame, direct identity/expression evidence. Dimensions: [480, 854]; SHA-256: 04fb2c17e05b4c8a36ed9f04e6328d2b56a371d35a5e406f2a80308f3ef2335e.

4. C:\Users\redio\Downloads\Larpy\assets\identity-video-5\frames\01-frame_0-01_38f.jpeg — Real selected relaxed closed-eye frame, support for proportions and relaxed forehead only. Dimensions: [480, 854]; SHA-256: 90cf85f853ffc45d886b610154ec3d3c862db50efd83263c964e82f8b6868b3e.

## Boundary and verified method

Original-sized overlay: outputs/front-smile-correction/boundary-overlay.png. Face/integration mask permits 343345 pixels and protects 1229183, with a 16-pixel interior-only blend. Hair/hairline, ears, background, shirt, shoulders and lower neck are protected. Master stays 1086x1448. The existing bounded compositor passed a real-file no-change dry run for this exact source/mask. Generate an aligned full-portrait candidate; verify geometry/aspect before any candidate-only resizing. Composite only inside this mask onto the immutable target, save lossless PNG, reopen and verify zero changed protected pixels and original dimensions. If alignment, anatomy or seams fail, reject it; do not widen the mask or automatically rerun.

The image tool exposes references/prompt, not masks, seed, model/quality controls or exact dimensions. Compositing enforces pixel protection, not likeness. The crop's limited resolution cannot establish high-resolution pores or exact identity.

## Actual prompt

~~~~text
Edit Reference 1, the existing standalone gray-background portrait. Correct ONLY the person's face and expression so this is recognizably the same face as the approved FRONT SMILE portrait in Reference 2, with the genuine smiling appearance supported by the actual archive frame in Reference 3. Preserve the existing frontal head position, overall head placement/scale, camera framing, hairstyle/hairline, ears, neck below the immediate jaw transition, black crew-neck shirt, shoulders, gray background and lighting.

REFERENCE ROLES
1. Existing standalone portrait, portrait-raw.png: edit target, composition, hair, photographic lighting and protected source pixels. Its current facial likeness was rejected; do not treat that face as identity authority.
2. approved-front-smile-reference.png: exact crop of the previously approved sheet's bottom-middle FRONT SMILE panel. Use its recognizable face proportions and smiling facial structure as the desired continuity reference. Do not copy its lower resolution, crop, background or framing.
3. frame_0:02_27f.jpeg: the user's selected REAL front-smile video frame from 5.zip. It is the direct appearance and expression evidence: actual eye/brow/mouth relationships, smile, teeth, lips, skin tone and sparse facial hair. Use this as the natural smile example the user requested.
4. frame_0:01_38f.jpeg: the user's selected REAL relaxed front frame, with eyes closed. Supporting facial proportions, relaxed forehead, hairline and lip/chin anatomy only. Do not close the eyes in the result.

Make a natural front-facing tooth-showing smile appropriate to the real smile frame and approved FRONT SMILE panel. Keep that person's actual brow, eye spacing, eyelid shape, nose, lips, smile width, cheek-to-jaw transition and chin. Do not invent a different face, enlarge the eyes, exaggerate jaw width, sharpen the cheeks or substitute a generic symmetrical model. Preserve ordinary reference-supported differences between features without deliberately adding unevenness, tilting the face or distorting one side. The earlier instruction to manufacture extra asymmetry is withdrawn.

Use naturally dark irises with small ordinary catchlights; no glowing amber/orange eyes or whitened sclera. Keep forehead lines faint, cheek hollows mild, and sparse moustache/chin hair consistent with the references. Let the smile move cheeks and eyelids naturally. Preserve the reference-supported tooth shape/spacing; no uniform veneer-like replacement teeth. Match the target portrait's natural skin tone and soft lighting; no beauty filter, invented pores, extra creases, artificial sharpening, grain or plastic smoothing.

Change the central face and immediate jaw contact only. Do not regenerate or restyle the hair, background, clothes, body, framing or other images. Return one complete standalone portrait at the target's existing composition, not a grid, comparison or facial crop. Local bounded compositing will preserve all pixels outside the permitted face/integration boundary; this prompt alone cannot enforce that boundary. This is one user-requested corrective attempt, not an automatic retry.
~~~~

## Acceptance and MYAISELF

Compare facial proportions and natural smile with both the approved smiling panel and real archive smile. Inspect eyes/teeth/lips, forehead/cheek subtlety, chin/hairline/neck boundaries, unchanged protected pixels and full-frame coherence. No guaranteed exact likeness. This is the one user-requested corrective operation; stop on critical failure and record it without automatic retry.

MYAISELF: (1) The asymmetry prompt is not proven to have caused identity drift, and matching an approved generated smile can conflict with real-photo anatomy. (2) Use the real smile as direct expression evidence, approved panel for requested continuity, remove deliberate unevenness, enforce the narrow boundary and judge the actual result. (3) READY for this explicitly requested edit with known limits; no other changes or retries authorized.
