# Human Joint Deformation · Optional measurements

[日本語ガイド](README.ja.md)

Extract these tools into their own folder. They run independently of the standard skill. Use the results to choose where to look more closely.

Match the rig controls, camera and body shape across versions. Compare the same area in the base pose, partway through the bend, at full bend and on the way back. Check the clavicle and shoulder blade when testing a shoulder, and the pelvis when testing a hip. Account for movement of the whole body when measuring local drift.

## Finger and toe thickness

Save this example as `samples.json` and run `python scripts/digit_thickness.py samples.json` from this folder. [digit_thickness.py](scripts/digit_thickness.py) uses Python 3.9+ and its standard library.

```json
{"little":{"rest":[[[0,1,0],[0,-1,0]],[[0,1,1],[0,-1,1]],[[0,1,2],[0,-1,2]]],"posed":[[[0,1,0],[0,-1,0]],[[0,0.5,1],[0,-0.5,1]],[[0,1,2],[0,-1,2]]]}}
```

For each label supply at least three ordered pairs of XYZ points, base to tip. Match the same skin locations, units and scale across poses. The two end pairs only estimate direction. Each interior span is projected perpendicular to the line between its neighboring midpoints. Here `thinnest` gives index 1 (zero-based), ratio 0.5. Compare width in a separate series. At a tight fold sample more densely and inspect the section visually. A ratio alone cannot reveal a flipped face or a change in contact.

## Check a mesh with Python

[scripts/joint_probe.py](scripts/joint_probe.py) uses only the Python 3.9+ standard library. Start Python in the extracted `scripts` folder and try this example.

```python
import joint_probe as jp

# List zero-based vertex IDs in order around the face.
points = [(0, 0, 0), (2, 0, 0), (2, 1, 0), (0, 1, 0)]
faces = [(0, 1, 2, 3)]
print(jp.face_metrics(points, faces)[0])

# Move one corner inward, as it might move during a bend.
points[2] = (0.4, 0.2, 0)
assert jp.face_metrics(points, faces)[0]["folded"]
```

`face_metrics(points, faces, region=None)` accepts XYZ positions and indexed triangles or quads. It returns results keyed by zero-based face ID. Pass vertex IDs as `region` to include only faces that have at least one selected vertex.

| Result | How to read it |
|---|---|
| `edge_ratio` | Longest edge divided by shortest edge, or `None` if an edge has zero length. Look for clusters of stretched faces. There is no universal cutoff. |
| `degenerate` | An edge or corner has collapsed, or the corner edges are effectively collinear. |
| `folded` | A quad's corner normals cancel out or a corner normal points against their average. A concave quad can trigger this warning. A single pose cannot establish that a whole face flipped as a unit. Triangulated input cannot reveal how the original quad twisted. |

`bone_deviation(expected, actual)` compares positions rigidly attached to a bone with the corresponding skinned vertices. Match the point order, coordinate space and units. Compare the median and 90th percentile with the original. Allow soft tissue to move relative to the bone. The output uses the input units.

If an export changes vertex or face order, establish the correspondence again before comparing IDs. Track contact between separate surfaces independently from buckling in neighboring faces.

## Inspect a pose in Blender

[scripts/blender_probe.py](scripts/blender_probe.py) reads the current scene using Blender's Python environment. Add the extracted `scripts` folder to the Python search path in Blender. Set the following variables for your model.

- `mesh` and `rig` are the mesh and armature objects. Use a modifier stack that preserves vertex and face correspondence.
- `ids` lists the vertex IDs in the region of interest.
- `groups` maps each bone name to the vertex IDs you expect to follow it.

Run the first block in the base pose.

```python
import joint_probe as jp
import blender_probe as bp

def capture():
    return bp.snapshot(mesh, rig, groups.keys())

rest = capture()
pairs_before = bp.crossings(rest, ids)
```

Change the pose on the same rig, then run the next block in the same Python session.

```python
posed = capture()
pairs_after = bp.crossings(posed, ids)
metrics = jp.face_metrics(posed["points"], posed["faces"], ids)
suspects = [i for i, m in metrics.items() if m["degenerate"] or m["folded"]]
print(bp.measure(rest, posed, groups))
```

For geometry alone, use `bp.snapshot(mesh)` and skip `bp.measure`. Positions are in world millimeters. Set `mm_per_unit` if you need to override the scene scale.

`crossings` returns candidate pairs of intersecting triangles that share no vertices. Only one triangle in a pair needs to touch the selected region. Check penetration depth, visibility and release during motion separately.

## Test a wrist with a helper bone

If the distal bone starts at the joint center and its local +Y axis points down the limb, try `bp.bands(rest, ids, proximal, distal, distance=20, half_width=6, radius=32)`. This selects a band of vertices on each side of the joint. Set the bone names and dimensions for your rig. Select vertices manually if the pivot or axis convention differs.

For a helper that follows half the rotation about the same pivot and axis, let the two original weights be `a` and `b`. Transfer `h/2` from each to the helper to preserve the total, with `0 ≤ h ≤ 2 min(a, b)`. This approximates the original motion at small angles. Retest deep bends and twists.

## Run the tests

Run these commands from the folder containing this README. The second command is for Blender users. The tests construct their own geometry.

```sh
python -m unittest discover -s tests -v
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P tests/blender_smoke.py
```
