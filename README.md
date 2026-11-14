# Larpy — Precise Personal Photo Editing

The current six-view reference sheet replaces its two center faces with the neutral and smiling standalone portraits supplied by the user. The final faces are directly composited from those portraits after uniform resizing. All four side panels, labels and borders retain the original pixels.

![Current sheet](images/sheet-fixed.png)

The user explicitly authorized GitHub publication of these four images on 2026-11-14:

- [Fixed sheet](images/sheet-fixed.png)
- [Neutral FRONT portrait](images/front-neutral.png)
- [FRONT SMILE portrait](images/front-smile.png)
- [Original clean sheet](images/sheet-original.png)

The original uploads retain their exact file bytes. The completed 1536 × 1024 sheet passed comparison with the original: zero changes in 1,124,364 pixels outside the two center panels. Within each panel, 96,820 opaque source pixels exactly match the resized supplied portrait. Background and lower-neck edges use generated layout support and local compositing. User likeness review remains pending.

[CONTINUE.md](CONTINUE.md) carries the current task, latest requests, permissions, MYAISELF review and historical source requirements. [STATE.json](STATE.json) is its machine-readable companion. [Image notes](images/README.md) map the uploads; [verification](reviews/sheet-center-swap.json) records hashes, transforms and preservation checks; [review](reviews/sheet-center-swap-review.md) distinguishes source fidelity from real-world likeness.

Café testing remains parked pending the next concrete request and its inputs. Other personal media and intermediate images remain ignored. The four named images are the explicit exception to the prior image-publication restriction. Accepted Graphify/Understand instructions remain reference material; no native pipeline or automatic cross-chat synchronization is claimed.

Historical photographic requirements and earlier failed attempts remain in PROJECT_BRIEF.md, MYAISELF.md, prompts/ and reviews/. They do not override the live state in CONTINUE.md and STATE.json. The offline bounded compositor and its existing tests remain under src/.
