# Current execution delta

Version 1: one call consumed; protected pixels passed, local wall/hair integration failed. Version 2: head down, hand at forehead/temple, with necessary arm/sleeve changes; proposed 49,772-pixel union and three reference transmissions await approval. See STATE.json and prompts/VARIANT_2_EXECUTION_PACKAGE.md. The map below is the retained pre-generation version-1 map, not live approval state.

# Requirements map — current café task

This map uses the current user choices and selected files only. The original boutique/gray-outfit/bowed-head specifics are superseded. No other project history, instructions or user files outside Pictures/Downloads are used.

| Input / requirement | Intended behavior | Enforcement / evidence | Acceptance or permission gate |
| --- | --- | --- | --- |
| Pose (33).jpg | Master for café, pose, outfit, lighting and pixels | Actual file inspected; 736 x 981 RGB; SHA-256 pinned | Source remains immutable |
| Selected November 12 PNG | Identity and hair appearance | User explicitly selected the generated six-view sheet | No claim that rendered views prove anatomy |
| Head pose | Preserve upright image-right turn and gaze | Prompt and direct visual comparison to master | No bowed head or portrait-angle paste |
| Head/hair/ears/neck | Local identity replacement and integration | Fixed 16,715-pixel binary mask; interior-only blend | Proposed orange overlay must receive approval |
| Source earring and neck tattoo | Do not inherit them into selected identity | Both lie inside proposed head/neck region | Explicitly described in package |
| Clothing/body/hands/wrists/café | Preserve original outside local overlap | 705,301 protected pixels compared exactly to master | Zero changed protected pixels |
| Source crop | Provide lighting and shoulder/collar context | 400 x 400 crop at (160,140,560,540), exact source-pixel check | Crop is context, never an edit boundary |
| Model output size | Fit only an already aligned square candidate | Tested candidate-only Lanczos downsample to 400 x 400 | Reject wrong aspect, insufficient size, transparency, orientation or shifted landmarks |
| Compositing | Copy original; accept generated pixels only inside mask | Offline utility; lossless save/reopen and source hashes | No global resize, recolor, sharpening or compression |
| Generation/transmission | One initial attempt with exactly two named references | Concrete complete package in prompts/ | Explicit user approval still missing |
| Wrist correction | None for this first attempt | No wrist mask or correction operation | Natural cuff shadows do not establish a defect |
| Visual result | Recognizable and photographically coherent | Six independent visual categories; matched full-frame/native boundary inspection | All visual results pending a generated candidate |
| Failure | Reject without promotion or automatic retry | Record observation, uncertainty and a concrete corrective change | Original stays master |
| Publication | Private text/code repository | Verified private and existing account write permission; Git allowlist | No personal image binaries or overlays in Git |
| File access | Pictures and Downloads only | Checkout, diagnostics and outputs under Downloads/Larpy | No reads/moves from former checkout |

## Current flow

Verified source + approved appearance -> fixed proposed boundary + complete prompt + named transmissions -> explicit package approval -> one generation -> candidate-only preparation and framing check -> bounded composite -> decoded-pixel check AND six visual checks -> accept or reject.

The utility enforces mask geometry and preservation, not the appropriateness of the mask, identity similarity or image-tool permission. Those remain designer inspection and approval responsibilities.

## Implementation and onboarding

Read PROJECT_BRIEF.md and STATE.json first, then the single image-execution package, MYAISELF review, this map and verification evidence. The prepare function accepts an opaque square candidate; compose validates boundary/blend/patch coverage; verify compares the saved output to the immutable master. Tests cover nonzero edits, safety boundaries and preparation without a real identity generation. The real-file dry run retains every decoded source pixel.

## Principal unresolved risks

Generated-sheet likeness is uncertain; candidate framing or head anatomy may drift; color and local wall/collar shadows may integrate poorly. A numeric preservation pass cannot waive those failures. Approval readiness does not guarantee an acceptable image.
