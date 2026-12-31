# Human Joint Deformation

[日本語](README.md) · [Download the skill](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-skill.zip) · [Skill](skills/human-joint-deformation/SKILL.md) · [MIT](LICENSE)

A software-independent AI skill for reviewing and improving joint deformation in 3D human characters. It covers the shoulders, elbows, wrists, fingers, hips, knees, ankles, toes, neck and spine. The instructions are in Japanese. You can ask your assistant to work in English.

## What to look for

- **Base pose.** Separate intended contact from penetration. Check whether the issue was already present before the edit.
- **Motion.** Keep folds that stay on the compressed side, preserve the silhouette and release smoothly. Check the way back as well as the bend.
- **Individual faces.** A single face can buckle even when there are no intersecting triangle pairs. Inspect the frames around a sudden change.

Compare the same body shape, pose and view. Start with joint alignment, existing loops and weights. Only keep changes that also work in other relevant poses. Respect stricter requirements for collision simulation or solid output.

## Use

Copy [the skill folder](skills/human-joint-deformation) into your agent's skills directory. For a user-wide Codex installation, use `$CODEX_HOME/skills/` or `~/.codex/skills/` if unset. You can also use the instructions as a manual checklist.

> $human-joint-deformation Review the shoulder as the arm lifts and lowers. Identify which folds to keep and where the surface buckles. Compare the source and the revision without editing either model.

Direct manipulation requires access to the model and a compatible tool. For visual review, supply matching views of the base pose, intermediate frames, full bend and return.

## Optional diagnostics

[The Python module](skills/human-joint-deformation/scripts/joint_probe.py) uses the Python 3.9+ standard library. It accepts XYZ positions and indexed triangles or quads. [The Blender adapter](skills/human-joint-deformation/scripts/blender_probe.py) reads evaluated geometry and pose bones and can identify candidate self-intersections. See the [measurement examples](skills/human-joint-deformation/references/measurement.md).

Run `python -m unittest discover -s tests -v` from the repository root. The separate Blender smoke test uses synthetic geometry.

The text and code are released under the [MIT License](LICENSE). No character meshes or rig assets are included.
