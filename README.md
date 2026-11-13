# Larpy — Precise Personal Photo Editing

Current task: replace the head identity in Pose (33).jpg using the user-selected November 12 generated appearance sheet. Preserve the café, burgundy outfit, body/hands and upright right-facing head pose. The earlier boutique/bowed-head plan has been superseded.

This repository is private. All local project work is in Downloads/Larpy; permitted user-file roots are Pictures and Downloads. Original images remain in place and immutable. Personal image binaries and generated artifacts are Git-ignored. No identity image has been generated or transmitted to an image service.

## Current gate

The concrete proposal is in prompts/IMAGE_EXECUTION_PACKAGE.md. It includes exact references, the complete prompt, original-size boundary artifacts, verified local preservation and named transmissions. Wait for separate explicit user approval before generation or transmission. Current permissions are in STATE.json.

## Small project structure

- PROJECT_BRIEF.md: current choices, complete historical photographic declaration, reference roles, method and acceptance rules.
- MYAISELF.md: complete self-prompt, current specifications, declaration and acceptance criteria.
- prompts/: actual proposed prompt and full approval package.
- reviews/: source hashes, preservation dry run, verification and requirements/skill mapping.
- src/: offline candidate preparation, bounded compositor and synthetic tests.
- assets/ and outputs/: local ignored images and diagnostics.

No additional agents, browser, plugins, installations or external research were used. Existing Git authentication can publish text/code to this user-supplied private repository.

## Checks and use

~~~powershell
python -B -m unittest discover -s src -p "test_*.py" -v
python -B src/bounded_composite.py --help
~~~

The prepare command handles candidate-only square resizing; compose requires exact source/candidate/mask/output/report paths and patch origin; verify checks protected decoded pixels. See the package for this task's exact geometry. No utility calls an image model or enforces user approval automatically: the approval gate governs the agent's workflow.

Twenty-one synthetic tests passed. The café JPEG and proposed masks passed a no-change preservation dry run at 736 x 981 with zero changed protected pixels. This is preservation evidence, not a likeness or realism result. Reject any critical visual failure and never promote it to master.
