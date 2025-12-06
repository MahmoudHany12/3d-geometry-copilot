"""Registry of shape generators and approximations.

This provides a mapping from natural shape names to generator functions that
produce (vertices, faces) meshes using `agent.tools.geometry_tool` primitives.

The implementations are intentionally simple: animals/faces are approximated
by composing spheres, cones and cylinders. This gives a working fallback for
underspecified prompts and lets the agent generate many shapes without ML.
"""
from typing import Callable, Dict, Any, List, Tuple
import numpy as np

from .tools import geometry_tool as geom

Mesh = Tuple[np.ndarray, List[List[int]]]


def _merge_meshes(meshes: List[Mesh]) -> Mesh:
    verts_list = []
    faces_list = []
    offset = 0
    for verts, faces in meshes:
        verts = np.asarray(verts, dtype=float)
        verts_list.append(verts)
        # offset faces indices
        for f in faces:
            faces_list.append([i + offset for i in f])
        offset += len(verts)
    if verts_list:
        allv = np.vstack(verts_list)
    else:
        allv = np.zeros((0, 3), dtype=float)
    return allv, faces_list


def gen_sphere(params: Dict[str, Any]) -> Mesh:
    r = float(params.get("radius", 1.0))
    seg = int(params.get("segments", 24))
    rings = int(params.get("rings", 16))
    return geom.mesh_sphere(r, segments=seg, rings=rings)


def gen_cylinder(params: Dict[str, Any]) -> Mesh:
    r = float(params.get("radius", 1.0))
    h = float(params.get("height", 1.0))
    seg = int(params.get("radial_segments", 32))
    return geom.mesh_cylinder(r, h, radial_segments=seg)


def gen_cube(params: Dict[str, Any]) -> Mesh:
    s = float(params.get("side_length", 1.0))
    return geom.mesh_cube(s)


def gen_cone(params: Dict[str, Any]) -> Mesh:
    r = float(params.get("radius", 1.0))
    h = float(params.get("height", 1.0))
    seg = int(params.get("radial_segments", 24))
    return geom.mesh_cone(r, h, radial_segments=seg)


def gen_dog(params: Dict[str, Any]) -> Mesh:
    # crude composite dog: body (sphere stretched), head (smaller sphere), 4 legs (cylinders), tail (cone)
    body_r = float(params.get("body_radius", 0.6))
    head_r = float(params.get("head_radius", 0.25))
    leg_r = float(params.get("leg_radius", 0.08))
    leg_h = float(params.get("leg_height", 0.4))
    tail_r = float(params.get("tail_radius", 0.06))
    tail_h = float(params.get("tail_height", 0.4))

    # body as sphere centered at origin but scaled in x axis later (approx)
    body_verts, body_faces = geom.mesh_sphere(body_r, segments=20, rings=12)
    # scale body in x to make ellipse
    body_verts = body_verts.copy()
    body_verts[:, 0] *= 1.6

    # head
    head_verts, head_faces = geom.mesh_sphere(head_r, segments=16, rings=10)
    head_verts = head_verts.copy()
    head_verts[:, 0] = head_verts[:, 0] * 0.8 + 0.9 * body_r  # translate forward
    head_verts[:, 1] = head_verts[:, 1] * 0.9 + 0.15

    # legs
    legs = []
    leg_positions = [(-0.5, -body_r, 0.25), (0.5, -body_r, 0.25), (-0.5, -body_r, -0.25), (0.5, -body_r, -0.25)]
    for (x, y, z) in leg_positions:
        lv, lf = geom.mesh_cylinder(leg_r, leg_h, radial_segments=12)
        lv = lv.copy()
        lv[:, 0] += x
        lv[:, 1] += y - leg_h / 2
        lv[:, 2] += z
        legs.append((lv, lf))

    # tail
    tail_v, tail_f = geom.mesh_cone(tail_r, tail_h, radial_segments=12)
    tail_v = tail_v.copy()
    tail_v[:, 0] = tail_v[:, 0] * 0.5 - 1.1 * body_r
    tail_v[:, 1] += 0.1

    meshes = [(body_verts, body_faces), (head_verts, head_faces)] + legs + [(tail_v, tail_f)]
    return _merge_meshes(meshes)


def gen_cat(params: Dict[str, Any]) -> Mesh:
    # reuse dog but smaller and pointy ears (approx)
    m, f = gen_dog(params)
    return m, f


def gen_human_face(params: Dict[str, Any]) -> Mesh:
    # very rough human face: an ellipsoid with simple nose (cone) and eyes (small spheres)
    face_r = float(params.get("face_radius", 0.4))
    eye_r = float(params.get("eye_radius", 0.03))
    nose_r = float(params.get("nose_radius", 0.05))
    nose_h = float(params.get("nose_height", 0.08))

    fv, ff = geom.mesh_sphere(face_r, segments=32, rings=18)
    fv = fv.copy()
    fv[:, 0] *= 0.9
    fv[:, 1] *= 1.1

    # eyes
    left_eye_v, left_eye_f = geom.mesh_sphere(eye_r, segments=12, rings=8)
    left_eye_v[:, 0] += 0.12
    left_eye_v[:, 1] += 0.05
    left_eye_v[:, 2] += 0.18

    right_eye_v, right_eye_f = geom.mesh_sphere(eye_r, segments=12, rings=8)
    right_eye_v[:, 0] -= 0.12
    right_eye_v[:, 1] += 0.05
    right_eye_v[:, 2] += 0.18

    # nose
    nose_v, nose_f = geom.mesh_cone(nose_r, nose_h, radial_segments=12)
    nose_v[:, 1] -= 0.02
    nose_v[:, 2] += 0.06

    return _merge_meshes([(fv, ff), (left_eye_v, left_eye_f), (right_eye_v, right_eye_f), (nose_v, nose_f)])


REGISTRY: Dict[str, Callable[[Dict[str, Any]], Mesh]] = {
    "sphere": gen_sphere,
    "cylinder": gen_cylinder,
    "cube": gen_cube,
    "cone": gen_cone,
    "dog": gen_dog,
    "cat": gen_cat,
    "human_face": gen_human_face,
    "face": gen_human_face,
}


def generate_mesh(name: str, params: Dict[str, Any]) -> Mesh:
    key = name.lower().strip()
    if key in REGISTRY:
        return REGISTRY[key](params)
    # fallback: try sphere with size hint
    if "radius" in params:
        return gen_sphere(params)
    return gen_sphere({"radius": params.get("size", 1.0)})
