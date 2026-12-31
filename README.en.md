# Human Joint Deformation

**[Download the standard skill (no Python required)](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-skill.zip)** · [Read the skill](skills/human-joint-deformation/SKILL.md) · [日本語](README.md) · [MIT](LICENSE)

A software-independent AI skill for reviewing and improving joint deformation in 3D human characters. It covers the shoulders, elbows, wrists, fingers, hips, knees, ankles, toes, neck and spine. The instructions are in Japanese. You can ask your assistant to work in English.

**The standard ZIP contains only `SKILL.md` and `LICENSE`.** You can review poses using images alone. No scripts or specific 3D software are required.

## What to look for

- **Base pose.** Separate intended contact from penetration. Check whether the issue was already present before the edit.
- **Motion.** Keep folds that stay on the compressed side, preserve the silhouette and release smoothly. Check the way back as well as the bend.
- **Individual faces.** A single face can buckle even when there are no intersecting triangle pairs. Inspect the frames around a sudden change.

Compare the same body shape, pose and view. Start with joint alignment, existing loops and weights. Only keep changes that also work in other relevant poses. Respect stricter requirements for collision simulation or solid output.

## Use

- For a visual review, share [SKILL.md](skills/human-joint-deformation/SKILL.md) or paste the instructions into an AI that can read images. Include matching views of the base pose, intermediate frames, full bend and return.
- For an agent that supports [Agent Skills](https://agentskills.io/specification), extract the standard ZIP and place the `human-joint-deformation` folder in the agent's skills directory. For a user-wide Codex installation, use `$CODEX_HOME/skills/` or `~/.codex/skills/` if unset.

> $human-joint-deformation Review the shoulder as the arm lifts and lowers. Identify which folds to keep and where the surface buckles. Compare the source and the revision without editing either model.

Direct manipulation requires access to the model and a compatible tool.

**Upgrading from v0.1.0** — Check for local changes and move the old folder outside your skills directory before installing the standard version. Extracting over the old folder leaves its scripts in place.

## Optional diagnostics

[Download the measurement tools](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-measurements.zip) · [Guide and examples](measurements/README.md)

Extract the tools separately if you need measurements. [The Python module](measurements/scripts/joint_probe.py) uses the Python 3.9+ standard library to check triangles, quads and bone tracking. [The Blender adapter](measurements/scripts/blender_probe.py) reads evaluated geometry and pose bones and can identify candidate self-intersections.

GitHub's **Code → Download ZIP** and **Source code** archives include these tools. For the standard skill alone, use the download link at the top of this page.

The text and code are released under the [MIT License](LICENSE). No character meshes or rig assets are included.
