"""Run in a factory-startup background instance. No user assets are required."""
from pathlib import Path
import sys

import bpy

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "skills" / "human-joint-deformation" / "scripts"))
import joint_probe as jp
import blender_probe as bp

mesh = bpy.data.meshes.new("TestSurface")
obj = bpy.data.objects.new("TestSurface", mesh)
bpy.context.collection.objects.link(obj)
try:
    mesh.from_pydata([(0, 0, 0), (2, 0, 0), (2, 2, 0), (0, 2, 0),
                      (0.5, 0.3, -1), (0.5, 0.3, 1), (1.5, 0.3, 0)],
                     [], [(0, 1, 2, 3), (4, 5, 6)])
    state = bp.snapshot(obj)
    assert bp.crossings(state, [4])
    assert not jp.face_metrics(state["points"], state["faces"])[0]["folded"]
    for idx in (4, 5, 6):
        mesh.vertices[idx].co.z += 3
    mesh.vertices[2].co = (0.2, 0.2, 0)
    mesh.update()
    state = bp.snapshot(obj)
    assert not bp.crossings(state, [4])
    assert jp.face_metrics(state["points"], state["faces"])[0]["folded"]
    print("PASS: contact and a local face fold are independent")
finally:
    bpy.data.objects.remove(obj, do_unlink=True)
    bpy.data.meshes.remove(mesh)
