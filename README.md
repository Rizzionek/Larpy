# Larpy — Precise Personal Photo Editing

Current task: **replace the first café image's rejected trainers with the user's Timberland boots**. The two feet need different perspective/ankle alignment, with boot shafts hidden under the black denim hems. Retain the current face/hoodie/jeans and original room/pose. The actual Timberland reference was not attached, so no replacement has been generated yet. This is a missing-input blocker, not a permission gate.

[Timberland pre-edit plan](prompts/CAFE_TIMBERLAND_BLUEPRINT.md) · [Readiness and input hashes](reviews/cafe-timberland-readiness.json). The inspected planning overlay remains local/ignored at `outputs/lounge-timberland-plan/blueprint.png`.

Previous result: the first new café outfit/face image was delivered for review; its footwear is now rejected. It uses 2.jpg from elements.zip as the immutable warm wood/leather lounge master, with the provided brown hoodie (up/slightly back, front curls visible, no beanie), black wide-leg jeans and brown trainers. The source cross necklace is removed. The final 736 × 981 PNG is local/ignored at `outputs/lounge-outfit-1/cafe-outfit-final.png`.

[Pre-edit café blueprint](prompts/LOUNGE_FIRST_IMAGE_BLUEPRINT.md) · [Actual prompt](prompts/lounge-outfit-first-used.txt) · [Execution/assembly record](reviews/lounge-first-generation.json) · [Preservation](reviews/lounge-first-preservation.json) · [Review](reviews/lounge-first-review.md)

Preservation PASS: 571,239 unchanged source pixels outside the local edit; the original foreground table and tested hand regions are exact. The clothing drape/face are generated interpretations, so user likeness/outfit review is still required; the footwear has since been rejected. One model generation; all local assemblies rebuilt from the original. No failed image used as a new generation base.

The supplied Pose (32).jpg staircase/phone image is unchanged and awaits the user's ideas after the first-image review. Pinterest-only research was attempted but yielded no usable Pins; browser startup and public page access failed. [Pinterest access/attempt log](reviews/pinterest-second-image-research.md). No non-Pinterest substitute or fake reference shortlist is claimed.

Both scene files arrived in elements.zip; the wardrobe board and hood-position example were inline references. No new media is authorized for GitHub publication. Current standing constraints remain blueprint first, originals as attempt bases, no earrings/tattoos/crosses, and user-declared height 5 ft 10 in (177.8 cm) without uncalibrated height measurement/body stretching.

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
