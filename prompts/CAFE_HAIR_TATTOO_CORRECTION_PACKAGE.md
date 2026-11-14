# Preferred café version — hair, tattoos and earring correction

The user prefers the generated café face/pose and expressly requested only the hair correction and removal of all tattoos and the earring. Their red circles are annotations; the unmarked local candidate is the edit master. This request supersedes the prior hair/tattoo/earring preservation instruction for these regions only.

## Exact references

1. `outputs/cafe-face-only-test-1/candidate.png` — 1086 × 1448 clean, user-preferred café image; immutable composition/face/source-pixel master.
2. `images/sheet-fixed.png` — short close-curled hairstyle and hairline reference only; do not copy its face or pose into this correction.
3. `images/front-neutral.png` — supporting hairstyle/hairline reference only; do not transfer its studio presentation.

Transmit these three full files to the built-in image service for one requested edit. No marked-up image, cropped diagnostic, mask, archive, café image upload to GitHub, browser or external account is required. Exact input and mask hashes are recorded in `reviews/cafe-hair-tattoo-correction-inputs.json`. Actual prompt: `prompts/cafe-hair-tattoo-correction.txt`.

## Enforced boundary and verification

An original-size binary L-mode mask under `outputs/cafe-hair-tattoo-correction/boundary.png` permits 22,312 pixels and protects 1,550,216. It covers the old/new hair silhouette and immediate exposed-wall integration, neck tattoo, small earring/lobe region and tattooed image-left wrist/hand. Core face features at x=645..700,y=397..491 are protected. The original-sized overlay was inspected at native head and hand crops. The mask covers the visible ink; ordinary creases/shadows are not classified as tattoos.

The blend is the mean of the boundary and five inward square erosions, and is exactly zero outside the boundary. Existing `src/bounded_composite.py` passed a real-source no-change dry run with this exact source/mask/blend: zero changed pixels inside or outside; source files unchanged. After generation, inspect alignment and composition, copy only the permitted regions onto the clean master, save/reopen lossless PNG, and verify unchanged dimensions, inputs and exterior pixels. Do not expand the requested correction scope or automatically regenerate on failure. A later deterministic hair-margin refinement within the user-marked hair region is documented below; it used the same candidate.

Preservation will be relative to the **user-chosen 1086 × 1448 generated café version**, not retroactively relative to the unavailable original 736 × 981 JPG. Face likeness/recognition and local visual integration remain separate from numerical preservation.

## MYAISELF preflight

1. Objection: reducing hair exposes wall details, while tattoo removal can accidentally erase real skin shadows or alter hand anatomy. Regenerating the preferred face would also lose the user's chosen result.
2. Correction: use the portrait images only for hair, preserve the preferred facial features through original pixels, limit skin cleanup to the recorded small regions, and restore only the newly revealed wall within the hair boundary.
3. READY for this one explicitly requested correction. The exact-source preservation dry run passed; the actual candidate must still pass visual and final preservation checks. No automatic retry is authorized.

## Completed result and local refinement

One call was consumed. The initial composite was rejected for a back-hair remnant. The final hard boundary adds 1,517 pixels only in the local hair/background margin (23,829 permitted; 1,548,699 protected); skin-removal regions and protected face features are unchanged. The refined exact-source dry run and final preservation check passed. Final image: outputs/cafe-hair-tattoo-correction/cafe-corrected-final.png, 1086 × 1448 RGB. All source references remain unchanged. See reviews/cafe-hair-tattoo-correction-generation.json and reviews/cafe-hair-tattoo-correction-review.md. No more generation is authorized.
