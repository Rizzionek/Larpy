# Portrait sheet images

The user explicitly requested GitHub publication of these images on 2026-11-14.

| File | Role |
| --- | --- |
| [sheet-fixed.png](sheet-fixed.png) | Current six-view sheet for likeness review; center faces directly composited from the supplied portraits. |
| [front-neutral.png](front-neutral.png) | Uploaded neutral portrait for the top-center FRONT panel. |
| [front-smile.png](front-smile.png) | Uploaded smiling portrait for the bottom-center FRONT SMILE panel. |
| [sheet-original.png](sheet-original.png) | Uploaded clean sheet before center replacement. |

![Current six-view sheet](sheet-fixed.png)

The source uploads retain their exact original file bytes. The fixed sheet keeps the original 1536 × 1024 canvas and all 1,124,364 pixels outside the two center rectangles. Within the center panels, the supplied portraits were uniformly reduced to 34%; the faces and hair are opaque source-derived pixels, while background and lower-neck edges are blended into a generated layout candidate. This is a local composite. Resizing changes pixel sampling; matching the supplied portraits does not independently establish real-world likeness.

The smiling upload is the earlier generated candidate recorded in `reviews/front-smile-correction-generation.json`; it is not the historical final bounded composite. It was selected here because the user supplied this version for replacement.

Prompt, hashes, edit rectangles, and preservation checks: [sheet-center-swap.json](../reviews/sheet-center-swap.json). The unpublished layout candidate and local intermediate files remain in ignored `outputs/`.
