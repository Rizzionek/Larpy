# Larpy — Precise Personal Photo Editing

Current task: prepare a **face-only café prompt test**. The original café photo controls head turn/tilt, gaze, scale, body, outfit and framing. The identity sheet and neutral portrait supply facial appearance adapted to that projection. Preserve source hair, ears/earring, neck/tattoo and every scene element outside the facial edit. No image was generated for this prompt-only stage.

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

Café prompt preparation is current; no café image edit has been executed. Other personal media and intermediate images remain ignored. The four named images are the explicit exception to the prior image-publication restriction. Accepted Graphify/Understand instructions remain reference material; no native pipeline or automatic cross-chat synchronization is claimed.

Historical photographic requirements and earlier failed attempts remain in PROJECT_BRIEF.md, MYAISELF.md, prompts/ and reviews/. They do not override the live state in CONTINUE.md and STATE.json. The offline bounded compositor and its existing tests remain under src/.
