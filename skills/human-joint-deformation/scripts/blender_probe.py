"""Optional read-only adapter for Blender. See references/measurement.md."""

from math import isfinite
from operator import index

import bpy
from mathutils.bvhtree import BVHTree

import joint_probe


def snapshot(mesh, rig=None, bones=(), *, mm_per_unit=None):
    """Read a topology-preserving evaluated mesh and optional bones in world mm."""
    names = tuple(bones)
    if names and rig is None:
        raise ValueError("A rig is required for bone measurements")
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    obj = mesh.evaluated_get(graph)
    data = obj.data
    scale = 1000 * bpy.context.scene.unit_settings.scale_length if mm_per_unit is None else mm_per_unit
    if not isfinite(scale) or scale <= 0:
        raise ValueError("Expected a positive millimetre scale")
    faces = [tuple(p.vertices) for p in data.polygons]
    if (len(data.vertices) != len(mesh.data.vertices)
            or len(faces) != len(mesh.data.polygons)
            or any(f != tuple(p.vertices) for f, p in zip(faces, mesh.data.polygons))):
        raise ValueError("Use a topology-preserving mesh with stable vertex and face IDs")
    points = [(obj.matrix_world @ v.co) * scale for v in data.vertices]
    data.calc_loop_triangles()
    matrices = {}
    if names:
        arm = rig.evaluated_get(graph)
        for name in names:
            matrix = arm.matrix_world @ arm.pose.bones[name].matrix
            matrix.translation *= scale
            matrices[name] = matrix
    return dict(points=points, faces=faces, bones=matrices,
                triangles=[tuple(t.vertices) for t in data.loop_triangles],
                source=(mesh.as_pointer(), rig.as_pointer() if rig else None, scale))


def _ids(state, region):
    ids = set(map(index, region))
    if not ids or min(ids) < 0 or max(ids) >= len(state["points"]):
        raise ValueError("Select valid, nonempty vertex groups")
    return ids


def crossings(state, region):
    """Find disjoint-vertex triangle pairs with at least one selected vertex."""
    ids = _ids(state, region)
    triangles = state["triangles"]
    tree = BVHTree.FromPolygons(state["points"], triangles, all_triangles=True)
    return [(triangles[i], triangles[j]) for i, j in tree.overlap(tree)
            if i < j and not ids.isdisjoint(triangles[i] + triangles[j])
            and set(triangles[i]).isdisjoint(triangles[j])]


def measure(neutral, posed, groups):
    """Report deviations in mm. Groups maps each bone name to its own vertex IDs."""
    if (neutral["source"] != posed["source"] or neutral["faces"] != posed["faces"]
            or len(neutral["points"]) != len(posed["points"])):
        raise ValueError("Use the same mesh, topology, rig and units in both poses")
    if not groups:
        raise ValueError("Provide a vertex group for each bone to compare")
    result = {}
    for name, region in groups.items():
        ids = sorted(_ids(neutral, region))
        motion = posed["bones"][name] @ neutral["bones"][name].inverted()
        result[name] = joint_probe.bone_deviation(
            [motion @ neutral["points"][i] for i in ids],
            [posed["points"][i] for i in ids])
    return result


def bands(neutral, region, proximal, distal, *, distance, half_width, radius):
    """Optional paired bands for rigs where distal local +Y follows the limb."""
    if not 0 < half_width < distance or radius <= 0 or proximal == distal:
        raise ValueError("Choose distinct bones and non-overlapping positive bands")
    pivot = neutral["bones"][distal]
    axis = pivot.to_3x3().col[1].normalized()
    result = {proximal: [], distal: []}
    for i in sorted(_ids(neutral, region)):
        offset = neutral["points"][i] - pivot.translation
        t = axis.dot(offset)
        if abs(abs(t) - distance) < half_width and (offset - t*axis).length < radius:
            result[distal if t > 0 else proximal].append(i)
    if not all(result.values()):
        raise ValueError("Check the pivot, limb axis, selected vertices and dimensions")
    return result
