# Human Joint Deformation

**[Download the English skill](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-skill.zip)** · [Read the skill](skills/human-joint-deformation/SKILL.md) · [日本語の使い方](README.ja.md) · [日本語版をダウンロード](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-skill-ja.zip)

When an elbow bends, the skin on the inside folds against itself. Which overlaps should you keep, and which ones need a fix?

This AI skill helps you review joint deformation in 3D human characters. It works across 3D tools and game engines, from shoulders and hips to fingers, toes and the spine.

**No Python required.** Each language edition contains just `SKILL.md` and `LICENSE`. You can review poses with an AI that accepts images or use the instructions as a checklist.

## What to look for

| Check | Ask |
|---|---|
| Base pose | Is the contact intentional? Was the penetration already there before the edit? |
| Motion | Does the inner crease compress and release smoothly while the outside retains its volume? |
| Individual faces | Does a face collapse, twist or fold back on itself, even if no other face intersects it? |

An overlap hidden inside a deep elbow crease may be fine. If the outside of the elbow briefly spikes, step through the surrounding frames and track the same face as the arm straightens.

## Use the skill

- **For a visual review**, attach [SKILL.md](skills/human-joint-deformation/SKILL.md) or paste the instructions into your chat. Share matching views of the base pose, a partial bend, the deepest bend and the return.
- **For an [Agent Skills](https://agentskills.io/specification) installation**, download one language edition and extract the `human-joint-deformation` folder into your agent's skills directory. For a user-wide Codex installation, use `$CODEX_HOME/skills/` or `~/.codex/skills/` if unset.

Both editions use the same skill name. To switch languages, check for local changes and move the previous folder outside your skills directory before installing the other edition. This also keeps old scripts from v0.1.0 out of the new installation.

### Example requests

> $human-joint-deformation The groin pulls to one side halfway through a squat. Compare the descent and return. Which contacts can stay, and which deformations need attention? Review only. Leave the model unchanged.

> $human-joint-deformation Improve the hollow at the tip of the shoulder as the arm lifts. Protect the original and the face. Check how the clavicle, shoulder blade and upper arm move together before adding any correctives.

> $human-joint-deformation My little toe flattens only when I combine the group curl with an individual edit. Compare the final joint angles and pad thickness with limits on and off, in the air and on the floor.

To move the rig or edit the mesh directly, the assistant needs access to the model and a compatible tool.

## Optional measurements

[Download the measurement tools](https://github.com/lllegss/human-joint-deformation/releases/latest/download/human-joint-deformation-measurements.zip) · [English guide](measurements/README.md) · [日本語ガイド](measurements/README.ja.md)

Extract these tools separately if you need numbers. The Python 3.9+ module checks for collapsed faces, possible quad folds and deviations from bone motion. The read-only Blender adapter captures evaluated geometry and finds candidate intersections between triangles.

Use the [digit thickness check](measurements/README.md#finger-and-toe-thickness) to locate the thinnest section during a curl.

GitHub's **Code → Download ZIP** and **Source code** archives include the optional tools. Use the links at the top of this page for the skill alone.

## Examples from research and simulation

For timing examples, compare [rapid grip and release](https://doi.org/10.3390/biomimetics8020244) with [cylinder grip](https://pubmed.ncbi.nlm.nih.gov/22526512/). For soft tissue, [OpenOPPAI](https://openoppai.com/) demonstrates contact sharing and [NatuPy](https://github.com/mino-minomushi/NatuPy) models chest motion. These are simulation references. NatuPy does not model touch.

## License

The instructions and code are available under the [MIT License](LICENSE). The downloads contain no character meshes, rigs or production assets.
