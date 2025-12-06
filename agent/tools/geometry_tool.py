from math import pi
from typing import List, Tuple
import numpy as np


def mesh_cylinder(radius: float, height: float, radial_segments: int = 32) -> Tuple[np.ndarray, List[List[int]]]:
    """Create a simple cylinder mesh centered at origin along Y axis.

    Returns vertices as an (N,3) numpy array and faces as list of 1-based index lists.
    Faces use quads for the side and triangles for caps.
    """
    verts = []
    faces: List[List[int]] = []
    half_h = 0.5 * height
    # circle points: bottom ring then top ring
    for ring_y in (-half_h, half_h):
        for i in range(radial_segments):
            theta = 2.0 * pi * i / radial_segments
            x = radius * np.cos(theta)
            z = radius * np.sin(theta)
            verts.append([x, ring_y, z])

    # center points for caps
    top_center_idx = len(verts) + 1
    verts.append([0.0, half_h, 0.0])
    bottom_center_idx = len(verts) + 1
    verts.append([0.0, -half_h, 0.0])

    # side faces (quads) -- use 1-based indexing for OBJ-like output
    for i in range(radial_segments):
        a = i
        b = (i + 1) % radial_segments
        c = b + radial_segments
        d = a + radial_segments
        faces.append([a + 1, b + 1, c + 1, d + 1])

    # top cap (triangles)
    for i in range(radial_segments):
        a = radial_segments + i
        b = radial_segments + ((i + 1) % radial_segments)
        faces.append([top_center_idx, b + 1, a + 1])

    # bottom cap (triangles)
    for i in range(radial_segments):
        a = i
        b = (i + 1) % radial_segments
        faces.append([bottom_center_idx, a + 1, b + 1])

    return np.array(verts, dtype=float), faces


def mesh_cube(side: float) -> Tuple[np.ndarray, List[List[int]]]:
    """Create a cube centered at origin with given side length.

    Returns vertices and faces (quads).
    """
    s = side / 2.0
    verts = [
        [-s, -s, -s],
        [s, -s, -s],
        [s, s, -s],
        [-s, s, -s],
        [-s, -s, s],
        [s, -s, s],
        [s, s, s],
        [-s, s, s],
    ]
    # faces as quads (1-based)
    faces = [
        [1, 2, 3, 4],  # back
        [5, 6, 7, 8],  # front
        [1, 5, 8, 4],  # left
        [2, 6, 7, 3],  # right
        [4, 3, 7, 8],  # top
        [1, 2, 6, 5],  # bottom
    ]
    return np.array(verts, dtype=float), faces


def mesh_sphere(radius: float, segments: int = 24, rings: int = 16) -> Tuple[np.ndarray, List[List[int]]]:
    """Generate a UV-sphere approximation centered at origin.

    Returns vertices and triangle faces (1-based indices).
    """
    verts = []
    faces: List[List[int]] = []
    for iy in range(rings + 1):
        v = iy / rings
        theta = v * pi
        for ix in range(segments):
            u = ix / segments
            phi = u * 2.0 * pi
            x = radius * np.sin(theta) * np.cos(phi)
            y = radius * np.cos(theta)
            z = radius * np.sin(theta) * np.sin(phi)
            verts.append([x, y, z])

    def idx(i, j):
        return i * segments + (j % segments)

    for i in range(rings):
        for j in range(segments):
            a = idx(i, j)
            b = idx(i + 1, j)
            c = idx(i + 1, j + 1)
            d = idx(i, j + 1)
            if i != 0:
                faces.append([a + 1, b + 1, d + 1])
            if i != rings - 1:
                faces.append([b + 1, c + 1, d + 1])

    return np.array(verts, dtype=float), faces


def mesh_cone(radius: float, height: float, radial_segments: int = 24) -> Tuple[np.ndarray, List[List[int]]]:
    """Generate a simple cone with base centered at y=-height/2 and tip at y=+height/2.

    Returns vertices and faces (triangles for cap and side)
    """
    verts = []
    faces: List[List[int]] = []
    half_h = 0.5 * height
    # base ring
    for i in range(radial_segments):
        theta = 2.0 * pi * i / radial_segments
        x = radius * np.cos(theta)
        z = radius * np.sin(theta)
        verts.append([x, -half_h, z])
    tip_idx = len(verts)
    verts.append([0.0, half_h, 0.0])
    base_center_idx = len(verts)
    verts.append([0.0, -half_h, 0.0])

    for i in range(radial_segments):
        a = i
        b = (i + 1) % radial_segments
        # side triangle (a, b, tip)
        faces.append([a + 1, b + 1, tip_idx + 1])
        # base triangle (base_center, b, a)
        faces.append([base_center_idx + 1, b + 1, a + 1])

    return np.array(verts, dtype=float), faces


def volume_cylinder(radius: float, height: float) -> float:
    return pi * radius * radius * height


def surface_area_cylinder(radius: float, height: float) -> float:
    return 2 * pi * radius * (radius + height)


def volume_cube(side: float) -> float:
    return side ** 3


def surface_area_cube(side: float) -> float:
    return 6 * (side ** 2)


def round_floats_in_array(arr: np.ndarray, ndigits: int = 6) -> np.ndarray:
    return np.round(arr.astype(float), ndigits)


def validate_vertices(vertices: np.ndarray, tol: float = 1e-8) -> np.ndarray:
    """Remove near-duplicate vertices within tolerance and return unique array."""
    verts = np.asarray(vertices, dtype=float)
    unique = []
    for v in verts:
        if not any(np.allclose(v, u, atol=tol) for u in unique):
            unique.append(v)
    return np.array(unique, dtype=float)


def to_obj_string(vertices: np.ndarray, faces: List[List[int]]) -> str:
    lines = []
    for v in vertices:
        lines.append(f"v {v[0]:.6f} {v[1]:.6f} {v[2]:.6f}")
    for f in faces:
        lines.append("f " + " ".join(str(i) for i in f))
    return "\n".join(lines)