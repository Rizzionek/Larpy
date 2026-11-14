# Larpy — Precise Personal Photo Editing

Current task: **prepare the new clothing-only wardrobe master before two new pose images**. The user confirmed the attached brown hoodie, black wide-leg jeans and brown trainers as both wardrobe and layout reference. The actual outfit-board file is not yet accessible locally; request its original PNG/JPG in a ZIP early so existing fabric pixels can be retained. No clothing image has been altered/generated.

[Pre-edit wardrobe blueprint](prompts/WARDROBE_BLUEPRINT.md) · [Source readiness and constraints](reviews/wardrobe-reference-readiness.json)

Standing rules: make a blueprint before every alteration; start each replacement attempt from original files, never a failed generated candidate; proactively suggest useful tools/source inputs; no earrings, tattoos or crosses. User-declared height is 5 ft 10 in (177.8 cm), not a measurement from an uncalibrated photo. The wardrobe board is already isolated, so preserve it as a master rather than unnecessarily redraw fabric. Both new poses are pending.

The earlier café test remains 50/50: natural source detail is good, face/likeness unresolved. It is not an approved sole identity reference or the new wardrobe source. The historical records below retain that earlier work.

Previous test: **the verified original café photo is now the source master for the completed eye/profile correction**. The new ZIP supplied exactly Pose (33).jpg, matching the historical SHA-256. The 736 × 981 final PNG retains 704,699 original pixels outside the head/neck and wrist-ink boundary, preserving actual source fabric, wall, booth, marble and floor textures. Shorter hair and tattoo/earring removal were carried forward. User review rated the test 50/50; facial likeness remains unresolved and is not approved.

The final image is local/ignored at `outputs/cafe-original-eyes-profile/cafe-original-restored.png`. Original source and café output are not included in the existing media-publication allowlist.

[Actual prompt](prompts/cafe-original-eyes-profile-used.txt) · [Verified inputs](reviews/cafe-original-eyes-profile-inputs.json) · [Execution](reviews/cafe-original-eyes-profile-generation.json) · [Original-source preservation](reviews/cafe-original-eyes-profile-preservation.json) · [Designer/MYAISELF review](reviews/cafe-original-eyes-profile-review.md)

Earlier face-only test preparation and sheet references:

[Saved prompt](prompts/cafe-face-only-pose-test.txt) · [Attachment roles and limits](prompts/CAFE_FACE_ONLY_TEST_PACKAGE.md) · [Reference manifest](reviews/cafe-face-only-prompt-test.json)

The local reference ZIP is `outputs/cafe-face-only-prompt-test.zip` (ignored). It contains the prompt, sheet and neutral portrait. Add the original café photo from the user's message as Image 1; its original bytes are not included in that ZIP.

The current six-view reference sheet replaces its two center faces with the neutral and smiling standalone portraits supplied by the user. The final faces are directly composited from those portraits after uniform resizing. All four side panels, labels and borders retain the original pixels.

![Current sheet](images/sheet-fixed.png)

The user explicitly authorized GitHub publication of these four images on 2026-11-14:

- [Fixed sheet](images/sheet-fixed.png)
- [Neutral FRONT portrait](images/front-neutral.png)
- [FRONT SMILE portrait](images/front-smile.png)
- [Original clean sheet](images/sheet-original.png)

The original uploads retain their exact file bytes. The completed 1536 × 1024 sheet passed comparison with the original: zero changes in 1,124,364 pixels outside the two center panels. Within each panel, 96,820 opaque source pixels exactly match the resized supplied portrait. Background and lower-neck edges use generated layout support and local compositing. User likeness review remains pending.

[CONTINUE.md](CONTINUE.md) carries the current task, latest requests, permissions, MYAISELF review and historical source requirements. [STATE.json](STATE.json) is its machine-readable companion. [Image notes](images/README.md) map the uploads; [verification](reviews/sheet-center-swap.json) records hashes, transforms and preservation checks; [review](reviews/sheet-center-swap-review.md) distinguishes source fidelity from real-world likeness.

This continuation executed an initial native café test, a requested cosmetic correction and an original-source eye/profile correction. The latter two use bounded compositing; no automatic image-generation retry occurred. Other personal media and intermediate images remain ignored. The four named images are the explicit exception to the prior image-publication restriction. Accepted Graphify/Understand instructions remain reference material; no native pipeline or automatic cross-chat synchronization is claimed.

Historical photographic requirements and earlier failed attempts remain in PROJECT_BRIEF.md, MYAISELF.md, prompts/ and reviews/. They do not override the live state in CONTINUE.md and STATE.json. The offline bounded compositor and its existing tests remain under src/.
