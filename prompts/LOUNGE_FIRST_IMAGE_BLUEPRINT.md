# Café first image — pre-edit blueprint

Current request: change only the face/outfit of the original 2.jpg lounge photo, retaining the room, framing and seated pose. The second staircase image is reference/discussion only; do not edit it yet. Hood up, slightly back, no beanie, a little short front hair visible. Wardrobe: provided brown pullover hoodie, black wide-leg jeans, brown trainers. No earrings/tattoos/crosses. User-stated 5 ft 10 in is not a metric measurement obtainable from this seated image; do not stretch the body.

The original elements.zip contains only 2.jpg (736 × 981 RGB) and Pose (32).jpg (736 × 1308 RGB), with no instruction documents. The outfit board and hood example remain visible inline, not available as original local files. For a new worn pose, garment folds/light must be generated from those visual references; do not claim literal garment-pixel equality. Use the original café JPG for protected scene pixels.

## Blueprint before alteration

Diagnostic contact sheet: outputs/lounge-outfit-1/reference-and-blueprint.png. Left is the pixel-copied six-view identity guide; right is the separate green-boundary café plan. No annotation is part of the final photograph. The source hands and foreground wooden table are excluded from the edit. After inspecting the plan, the leg boundary was tightened to reduce unnecessary leather-seat exposure; final binary boundary: outputs/lounge-outfit-1/boundary-final.png. Blend: outputs/lounge-outfit-1/blend.png, the mean of the boundary and three inward erosions, exactly zero outside.

The exact-source no-change dry run passed at 736 × 981: 142,411 permitted pixels; 579,605 protected; zero changes inside/outside. Generate one source-based candidate, verify framing/alignment, resample only the candidate to the original canvas if needed, and composite inside this boundary with the existing bounded compositor. Save lossless PNG, reopen, compare exterior pixels and inspect face/hood/clothing, hands, feet, edges and occlusion at native and full-frame scales. The original stays immutable. Do not feed a failed generated result into another generation.

The image tool uses the last five conversation images because both the wardrobe and hood example exist only inline: garment board; hood example; stairs photo (ignore for rendering); clean café photo; combined identity/blueprint guide. The prompt defines their roles by visible content rather than raw image order. The guide is a non-generative contact sheet; source face-reference pixels are copied exactly. No previous 50/50 café face is used as identity authority.

## MYAISELF preflight

1. Objection: new clothing drape needs synthesis, and copying an unsuitable portrait angle or re-rendering the room would undermine identity/texture. The hood example's beanie/jewelry must not transfer.
2. Correction: source café controls pose and scene; outfit board controls wardrobe; six-view guide controls facial appearance; hood example controls only hood position. Use local boundaries, protect hands/table and retain exterior source pixels.
3. READY for one already-authorized café edit. Visual likeness and realistic material/drape still require inspection. Do not edit the staircase image or claim Pinterest examples were found when access failed.

## Delivered original-based assembly

The initial candidate was generated once. Initial assemblies were rejected for missed gray garment pixels and unnecessary hood-background transfer. Every new assembly restarted from the untouched original and the same unmodified candidate; no failed image was fed into another generation. The final clothing/hood boundary includes those source-remnant regions, excludes the precise source table mask and trims unnecessary window/sill transfer. Final allowed pixels: 150,777; protected: 571,239; exterior changes: zero. Actual final mask/blend: outputs/lounge-outfit-1/boundary-delivery.png and blend-delivery.png. Final: cafe-outfit-final.png. Evidence and source-preserving table/hand checks: ../reviews/lounge-first-generation.json. User likeness/outfit review remains pending.
