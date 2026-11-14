# Wardrobe reference blueprint — before any image alteration

Progress update: elements.zip later supplied both new poses but no original outfit-board file. The user prioritized the café image and said Continue. Its worn-pose edit used the inline board as visual wardrobe reference, a separate pre-edit mask blueprint, one fresh-source model call and original-based compositing. First output: outputs/lounge-outfit-1/cafe-outfit-final.png. Second image remains unchanged for discussion. Detailed current package: LOUNGE_FIRST_IMAGE_BLUEPRINT.md; the earlier source-intake plan below is historical. Literal garment-pixel identity is not claimed for newly synthesized seated drape.


Status: source outfit clarified; original outfit-board file bytes needed. No clothing image has been altered or generated.

The user confirmed that the attached image supplies both the outfit and the desired clothing-only presentation. It is a brown hoodie, black wide-leg jeans and brown trainers. Two new poses will be supplied later; do not reuse the café wardrobe or generate either person image yet.

```mermaid
flowchart TD
    O[Original outfit-board file] --> V[Verify dimensions, quality and file hash]
    V --> B[Draw garment layout and edit-mask blueprint]
    B --> R[Clothing-only wardrobe master]
    R --> H[Brown pullover hoodie]
    R --> J[Black wide-leg jeans]
    R --> S[Pair of brown trainers]
    R --> P1[First new pose — after it is supplied]
    R --> P2[Second new pose — after it is supplied]
    P1 --> Q[Check identity, outfit consistency and photographic integration]
    P2 --> Q
```

## Reference layout

The supplied portrait board already shows the garment-only presentation: hoodie in the upper-left/upper portion, jeans below the hoodie on the left, and a paired set of trainers at lower right, on a light neutral background. Keep the existing garment colors, visible material character, seams, cuffs/waistband, footwear details, arrangement and separation. Do not change black denim into the café trousers, replace the hoodie with the café quarter-zip, or replace trainers with boots.

Use an original-file copy as the initial wardrobe master wherever no new presentation is needed. That preserves the real source pixels and avoids unnecessary re-rendering of fabric. If a tighter isolation, background cleanup or rearrangement is requested, first mark exact garment/background boundaries on a separate diagnostic overlay and use the original clothing pixels wherever possible. A layout blueprint is a planning aid; it does not by itself preserve pixels or guarantee the first result.

## Needed input

The outfit board is visible in the conversation but its original PNG/JPG bytes are not in the current cloud workspace. Ask for this image as an original file inside a ZIP, proactively and before image alteration. ZIP transports the existing bytes; it does not create more detail or undo earlier compression. The source file permits a faithful master and pixel-based masks instead of blindly regenerating already-isolated garments.

Once the file arrives, verify and read it, create the actual source-based layout/mask overlay before altering any image, then complete the already-requested clothing-only reference. Do not ask for renewed permission merely because the missing file is now supplied. No extra image generation is necessary just to duplicate a board that is already isolated.

## Shared constraints for the later person images

- Same chosen hoodie, jeans and trainers across both poses, using one immutable wardrobe master.
- The user states they wear no earrings, tattoos or crosses. Interpret the last item as crosses/cross jewelry unless later clarified; do not add any of them.
- User-stated height is 5 ft 10 in = 70 in = 177.8 cm. Use it as a proportion target where appropriate. A single image does not establish metric height without a usable scale/camera reference; do not invent a height measurement or stretch limbs to arbitrary pixel proportions.
- Each candidate starts from original source files and references. If rejected, return to those originals rather than editing the failed generated candidate. First-pass acceptance is the aim, not a guarantee. No automatic regeneration loop.
- Before each alteration: inspect source quality/occlusion; map preserved and generated areas; record exact roles, prompt, method and expected limits; then inspect the result at native and sharing size.

Visible source fabric can be retained in a simple extraction. Dressing a person in a different pose will require changes to drape, perspective, occluded surfaces and lighting; identical garment pixels everywhere cannot be promised. Raise missing product/identity references when they would materially improve those later edits. The earlier café test remains rated 50/50 and its face is not an approved sole identity authority.

## MYAISELF preflight

1. Objection: regenerating a clothing board that already isolates the outfit can unnecessarily change fabric, seams and shoe details. A blueprint alone and a stated height do not establish texture fidelity or metric body scale.
2. Correction: obtain the original board file, retain it as the common wardrobe master, draw source-based garment/edit boundaries before changes, and start any replacement attempt from the originals. Use 177.8 cm as the user's declared target rather than a photo-derived measurement.
3. READY for source-file intake and the blueprint. Image alteration is waiting for accessible original board bytes; the two future poses have not been supplied.
