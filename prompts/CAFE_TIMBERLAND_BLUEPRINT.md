# Café Timberland replacement — pre-edit blueprint

Execution update: user subsequently requested searching the orange Timberland boot angles and starting generation. Official [classic wheat TB110061713 gallery](https://www.timberland.com/en-us/p/men/footwear-10039/mens-timberland-premium-6-inch-waterproof-boot-TB110061713) supplied seven inspected views. One original-source boot/hem candidate was generated and locally assembled. Final: `outputs/lounge-timberland-1/cafe-timberland-final.png`; face/hoodie/other jeans pixels retained, 705,164 pixels unchanged outside the boot/hem boundary. Actual source-based blueprint: `outputs/lounge-timberland-1/original-blueprint.png`. Evidence: ../reviews/cafe-timberland-references.json, ../reviews/cafe-timberland-generation.json, ../reviews/cafe-timberland-preservation.json, ../reviews/cafe-timberland-review.md. The initial missing-input planning text below is historical; it is no longer a blocker. No further generation is pending.

Initial status (superseded by the latest search instruction): BLOCKED ON MISSING BOOT REFERENCE, not permission. The user requests a fresh-source replacement of the unnatural trainers with their Timberland boots, retaining the current face and clothing. No boot photo/file/link accompanied the latest message. Do not guess the model, color, material, collar, outsole or wear, and do not silently substitute the tan boots from the historical white-tiled café scene.

## Geometry and appearance requirements

Use image coordinates rather than ambiguous anatomical right/left. Original 2.jpg is the geometry master; the existing crossed-leg pose stays fixed.

| Region | Required view and integration |
|---|---|
| A: raised crossed foot, upper image-left | Toe extends toward image-left, slightly upward, with ankle at the image-right end. Adapt the boot to this suspended foot's pitch, roll and foreshortening. Show the appropriate side/top and only the sole edge justified by that pose. Do not rotate a flat catalog view. |
| B: lower foot, lower image-left beside the table | Toe points diagonally lower-left. The camera looks down onto the toe box/laces; the heel sits below its ankle. Maintain believable sole/rug contact and a contact shadow, respecting the original table occlusion. This is a different boot projection from A. |
| Both hems | Black wide-leg denim overlaps and conceals the upper boot shaft/collar. Preserve natural hem thickness, compression/folds and a small shadow at the opening. No exposed tall shaft sitting on top of the jeans, detached ankle, duplicated same-foot boot or floating cut-out edge. |
| Light and texture | Match the warm café light, scene sharpness, scale and material response. Match the actual reference's boot construction/color/wear after it arrives. Do not globally sharpen, smooth or invent texture. |

The user's PNG description is a valid report of a cut-out appearance. PNG itself is lossless and does not cause incorrect perspective; the visible integration, shoe geometry and hem/ankle connection need correction. The prior review missed this user-visible issue; numerical preservation did not certify shoe realism.

## Fresh-source method and what stays fixed

1. Inspect the actual Timberland reference before generation. A clear side/three-quarter photo of the user's pair is the minimum useful input; an additional front/top view can reduce ambiguity. Original files in a ZIP preserve those bytes but do not increase their quality.
2. Before any photographic change, inspect the separate planning overlay at `outputs/lounge-timberland-plan/blueprint.png`. It compares original geometry and current appearance. Colored polygons are provisional planning regions, NOT a final pixel mask. Build/review the actual boot/hem boundary only after the boot silhouette is known.
3. Start the new boot candidate from the immutable original 2.jpg geometry and the actual boot reference. Do not submit the rejected trainer image as the new generation base. Do not regenerate face, hoodie or the full pair of trousers. Keep original leg/crossing geometry; allow only boot silhouettes and the immediately adjoining denim hems/folds needed for occlusion.
4. Assemble locally from the original room and the retained face/hoodie/jeans layers. The previous final is a frozen source of explicitly retained pixels, not a new model-edit base. Reuse lossless current pixels outside the new boot/hem boundary. This preserves the user's requested appearance without cumulative regeneration. No broad re-render just to swap shoes.
5. Verify original room preservation, unchanged retained face/hoodie/jeans outside the reviewed boot/hem boundary, source table/hand protection, dimensions and immutable input hashes. Inspect both ankle axes, distinct boot projections, paired left/right construction, hem occlusion, scale, lighting, rug contact and edges at native and sharing size.
6. One fresh-source attempt when the missing reference arrives. No automatic retries and no feeding a failed candidate back to the generator. If visually unsuccessful, mark rejected and restart from original inputs after addressing the specific issue.

No photograph has been edited or generated for this replacement yet. The staircase source remains unchanged and outside this task.

## MYAISELF

1. Objection: rotating one boot cut-out for both feet would repeat the issue. A global fresh render would also needlessly endanger face/clothing texture, and the exact Timberland reference is absent.
2. Correction: generate each boot in its original foot's projection, tuck the shafts under the black hems, and retain face/clothing pixels through local assembly. Use original pose geometry plus the actual pair's reference for the fresh boot generation.
3. BLOCKED on the missing boot reference only. The user already requested the bounded replacement; no renewed permission is needed. A first-pass success remains the goal, not a guarantee.
