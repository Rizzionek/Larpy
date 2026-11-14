# Larpy — Precise Personal Photo Editing

Current task: **refine the visible eye and apparent midface projection using the original café photo as the immutable texture/pixel master**. Keep the shorter hair and tattoo/earring removal. The prompt and bounded-edit method are prepared, but the original JPG is visible only as a conversation image/Windows path, not as accessible source bytes. Upload the original JPG inside a ZIP to continue the already-authorized correction. No new image was generated for this request.

[Prepared prompt](prompts/cafe-original-eyes-profile-correction.txt) · [Method and missing-file explanation](prompts/CAFE_ORIGINAL_EYES_PROFILE_PACKAGE.md) · [Readiness evidence](reviews/cafe-original-eyes-profile-readiness.json)

The prior completed hair/tattoo/earring correction remains untouched under ignored `outputs/cafe-hair-tattoo-correction/cafe-corrected-final.png`. Its face-feature pixels are identical to the first café test; that last bounded correction introduced no new blur there. Its 1,548,699 unchanged exterior pixels were verified relative to the selected generated version, not the unavailable original JPG.

[Previous cosmetic correction review](reviews/cafe-hair-tattoo-correction-review.md) · [Preservation evidence](reviews/cafe-hair-tattoo-correction-preservation.json)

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

One native café test and one later user-requested cosmetic correction have been executed. The correction uses bounded compositing; no automatic image-generation retry occurred. Other personal media and intermediate images remain ignored. The four named images are the explicit exception to the prior image-publication restriction. Accepted Graphify/Understand instructions remain reference material; no native pipeline or automatic cross-chat synchronization is claimed.

Historical photographic requirements and earlier failed attempts remain in PROJECT_BRIEF.md, MYAISELF.md, prompts/ and reviews/. They do not override the live state in CONTINUE.md and STATE.json. The offline bounded compositor and its existing tests remain under src/.
