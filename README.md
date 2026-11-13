# Larpy — Precise Personal Photo Editing

Latest result: the requested correction to the second generated image is complete. Standalone portrait outputs/front-smile-correction/portrait-front-smile.png now has a natural front smile guided by the approved FRONT SMILE panel and real archive frame_0:02_27f.jpeg. Bounded compositing verified zero changed pixels outside the face region (1,229,183 protected; 1086 x 1448). Ready for user likeness review, not a guarantee of identity. Deliberate added asymmetry withdrawn; its role in the earlier mismatch is unproven. No other images changed in this correction. Current evidence: reviews/front-smile-correction-review.md. CONTINUE.md and STATE.json govern live state; older proposals below are historical.

Latest task: prepare one realistic portrait from the real frames in Pictures/5.zip. Four selected frames (5, 23, 12, 16), full prompt and proposed transmissions are in prompts/REAL_FRAME_PORTRAIT_PACKAGE.md. No portrait generation/transmission yet: explicit package approval pending. The earlier generated identity sheet is superseded as identity authority. Café editing is parked. CONTINUE.md and STATE.json govern live state; older specifications below are historical.

## Cloud continuation

CONTINUE.md is the single portable continuation file for this photo project. It includes the current original-pose task, inputs/outputs, feedback, full prompt, state, MYAISELF, declaration, and complete accepted Graphify/Understand core skill sources under the existing restrictions. Its final gate tells Astra to confirm understanding and wait without tools or image generation. Supporting skill source does not install native runtimes. Local text/code-only ZIP: outputs/photo-project-cloud-continuation.zip; personal images are excluded. The separate original-pose two-image ZIP remains local and requires the user's choice to supply it elsewhere. No cloud server has been provisioned and the reported desktop error has not been diagnosed.

Latest request: restore the original upright right-facing pose and BOTH original hand positions after reviewing Pensive Café Booth Portrait.png. Current prompt: prompts/other-chat-original-pose.txt. Current two-image pack: outputs/other-chat-original-pose.zip (ignored). The earlier bowed-head/hand-to-face instructions below are superseded; STATE.json governs the live task. No image was generated for this prompt revision.

Current route: the user requested the second test in another chat. Use the two full, byte-exact source images and detailed prompt in the ignored outputs/other-chat-test-2 pack. Canonical prompt: prompts/other-chat-test-2.txt. Do not generate version 2 here or reuse cropped working previews as the final composition. STATE.json contains the live handoff state; the local package below is an earlier proposal.

Current state: two requested variants from the original cafe photograph. Version 1 used one model call and was rejected for a wall/hair integration artifact. No generated result is an accepted photographic master. The immutable original remains Pose (33).jpg.

Version 2 is a separate proposed pose: head bowed toward the lap, image-left hand raised to the forehead/temple, elbow bent, with nose/mouth/jaw visible. Its concrete package, expanded masks and third reference transmission await explicit approval. See prompts/VARIANT_2_EXECUTION_PACKAGE.md and STATE.json.

This repository is private. Personal photographs, generated images, diagnostic overlays and the user-supplied gesture attachment stay local and ignored by Git. New project work is under Downloads/Larpy; user-file roots remain Pictures and Downloads, with only the exact explicitly supplied attachment copied from its Temp path.

## Current documents

- PROJECT_BRIEF.md: current variant status plus retained photographic requirements.
- MYAISELF.md: complete self-prompt, declaration, specifications and acceptance rules.
- STATE.json: current permissions, inputs, verdict and next action; sole authority for live execution approval.
- prompts/: issued version-1 package and used prompt; proposed complete version-2 package.
- reviews/: approvals, explicit failure evidence, inputs/hashes, preservation checks and source-grounded mapping.
- src/: offline prepare/compose/verify utility and 21 passing synthetic tests.
- assets/ and outputs/: ignored personal images and local diagnostics.

The issued version-1 proposal and pre-execution mapping snapshot are historical source material. They do not override current STATE.json permissions or version-1 rejection.

## Verification and stop rule

The compositor has 21 passing synthetic tests. Version 1 preserved all 705,301 protected pixels but failed photographic review. Version 2's exact 512-pixel crop and union mask passed a real-file no-change dry run, protecting 672,244 pixels. Pixel equality is not a visual-quality verdict.

Inspect identity; head pose/scale/anatomy; hair/jaw/neck/collar; hand/arm/wrist anatomy and shadows; protected clothes/environment; full-frame coherence. Reject critical failures, preserve the original, and do not automatically retry.

~~~powershell
python -B -m unittest discover -s src -p "test_*.py" -v
python -B src/bounded_composite.py --help
~~~

No additional agents, browser, plugins, installations or external research were used. One approved image-tool generation and its two named reference transmissions have occurred; no version-2 generation or third-reference transmission has occurred.
