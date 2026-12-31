---
name: human-joint-deformation
license: MIT
description: "Review and improve joint deformation in rigged 3D human characters. Use for skinning, bone motion, edge loops, pinching, twisting, finger and toe collapse, joint limits, curl timing and soft-tissue contact in 3D tools and game engines. Distinguish base-pose penetration, natural skin folds and individual faces that buckle."
---

# Human Joint Deformation

**Preserve the shape over bony landmarks. Watch soft tissue compress and release.** An intersection count alone cannot tell you whether a bend looks natural.

## Separate three kinds of evidence

| What to inspect | What to look for |
|---|---|
| Base pose | Return to the base pose without changing the body shape. Distinguish intended contact from penetration. Check which problems existed before the edit and which appeared afterward. |
| Contact during motion | Keep overlap that stays inside the crease on the compressed side, preserves the silhouette and releases smoothly. Investigate surfaces poking through the outside, gaps, sudden jumps and distortion that persists on the way back. |
| Individual faces | A face can buckle without intersecting another face. At a spike or step, check edge stretch and compression, collapsed faces, twisting and flipped faces. If only the shading changes, inspect normals and display settings. |

Honor any stricter intersection requirements of the intended use, such as cloth simulation, collision detection or 3D printing.

## Compare before editing

1. Compare the original and candidate with the same body shape, pose and camera. Move from the base pose through the problem pose and back. Take smaller steps around any hitch and inspect it from another angle. With still images alone, leave motion and hidden geometry unconfirmed.
2. For a review request, leave the model unchanged. When editing, work on a copy, limit changes to the requested region and protect the face and any other specified areas. Check joint centers, rotation axes and how adjacent bones move together. Isolate the effects of existing correctives and helper bones one at a time.
3. Start without adding correctives. Let the cause guide changes to existing edge flow, loop spacing, face aspect ratios and weight transitions. Preserve each vertex's total weight and the influence of unrelated bones. Before adding vertices or changing connectivity, check the impact on UVs, attributes, morph targets and vertex IDs. Keep topology changes local.
4. Retest both sides, twists and other relevant motions. Keep only changes that show an improvement. Add a corrective only with permission and only where a visible problem remains. Reopen the saved copy and test it in the target application when relevant. Report what you checked, which contacts you kept and what remains unresolved.

## Test the joint in context

- **Shoulders and hips.** Compare one side moving alone with both sides moving together. Watch for a hollow at the shoulder tip during an arm raise and for the groin midline pulling to one side during a squat or wide stance.
- **Elbows, knees, fingers and toes.** At a deep bend, inspect the inner crease and the thickness of the outer curve together. Test joints in a chain individually, then in combination.
- **Wrists and ankles.** Combine flexion and extension with side bends and twists. If the hand or foot bends along with the joint over a broad area, check how far the bone influences extend.
- **Neck and spine.** Look for bending or twisting concentrated in a single segment and abrupt kinks between adjacent segments.

## Diagnose flattened fingers and toes

- **Trace the controls to the bones.** Combine a group stroke with an individual edit, go beyond the preset and return. Check final rotations after limits, IK and helper bones. Test locked digits, both sides and extension. When changing limits, keep stored values separate from evaluated angles. Verify that disabling limits restores the previous range, path and saved poses.
- **Match timing to the task.** In a rapid fist closure the middle joint (PIP) can lead, with the knuckle (MCP) or end joint (DIP) leading on release. For a cylinder grip try a later DIP onset. Separate thumb opposition from flexion and check which way the pad faces. Distinguish the big toe's IP joint from the lesser toes' PIP and DIP. Set upward and downward travel at the toe base (MTP) independently. Test a curl led by the tip with modest MTP flexion, both unloaded and against the floor. Compare onset, progress and final angle separately. Allow different tasks to use different sequences and ranges.
- **Track sections up to the nail.** Sample several dorsal and pad point pairs along each phalanx on the displayed rest surface. Exclude nails and neighboring digits. Follow the same vertices or triangle barycentric coordinates. Join adjacent pair midpoints to estimate the local axis. Project each span perpendicular to it to exclude lengthwise sliding. Measure width separately. Record the worst section and the bend angle where it occurs.
- **Isolate bone placement and weighting.** Inspect sections at several points along each phalanx, excluding tip handles. Check clearance inside that digit's own skin. Subtract bone radius when known. Vary estimated radii to test sensitivity and avoid imposing them as a skin displacement floor. If the axis already lies outside at rest, recheck alignment and correspondence. For collapse during bending, inspect distant bone influences and the transition from shared webbing to independent pads. Compare the original with a weights-only edit at identical bone angles. Change skinning methods separately and check webbing, dorsal roundness, adjacent digits and runtime cost.

## Review soft-tissue contact and motion

Separate the unloaded shape, sustained pressure and motion after release. For an upper arm against the chest or a thigh against the abdomen, track the contact patch and surrounding curves while preserving the underlying bones and attachments. When both sides yield, try dividing one indentation between them according to compliance. Applying the full correction twice can open a gap. Against a rigid support, assign the deformation to the body.

Compare lost volume with surrounding bulges and check for new protrusions. Replay identical input to compare an existing spring with a multi-point response in isolation. Inspect settling, frame-rate sensitivity and interaction cost. Label estimates and simplified simulations separately from measured data.
