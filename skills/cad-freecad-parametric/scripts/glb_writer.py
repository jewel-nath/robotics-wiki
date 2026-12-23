"""Write a CAD scene as one binary glTF (.glb) for a three.js page: no GUI, no extra packages.

Runs inside FreeCAD's Python (numpy is there). A part is a Part shape or a FreeCAD Mesh, with a
name, a colour and an optional group. Shapes are meshed face by face with smooth normals inside
each face, so a fillet looks round and an edge stays sharp. Meshes (STL parts) are written
without normals, so three.js draws them flat, as the CAD pictures do.

The model's frame is X forward, Y left, Z up, in millimetres; glTF is Y up, in metres, so each
point (x, y, z) is written as (x, z, -y) / 1000.

A scene can also carry a hierarchy of frames, such as an arm's links: a part
given in a frame moves with it, and the page turns a frame by changing its rotation.
"""
import json
import struct

import numpy as np

MM = 0.001


def _vec(a):
    from FreeCAD import Vector
    return Vector(float(a[0]), float(a[1]), float(a[2]))


def _arr(v):
    return np.array([v.x, v.y, v.z])


def _to_gltf(points):
    p = np.asarray(points, dtype=np.float64)
    return np.stack([p[:, 0], p[:, 2], -p[:, 1]], axis=1) * MM


def _face_arrays(shape, tolerance):
    """Each face's points, triangles and normals, smooth within the face."""
    out = []
    for face in shape.Faces:
        pts, tris = face.tessellate(tolerance)
        if not tris:
            continue
        p = np.array([(v.x, v.y, v.z) for v in pts])
        t = np.array(tris, dtype=np.uint32)
        a, b, c = p[t[:, 0]], p[t[:, 1]], p[t[:, 2]]
        fn = np.cross(b - a, c - a)                     # area-weighted triangle normals
        # turn the triangles round if their winding points into the solid: compare the largest
        # triangle with the face's own outward normal there
        k = int(np.argmax(np.linalg.norm(fn, axis=1)))
        try:
            centre = (a[k] + b[k] + c[k]) / 3.0
            u, v = face.Surface.parameter(_vec(centre))
            if float(np.dot(fn[k], _arr(face.normalAt(u, v)))) < 0:
                t = t[:, [0, 2, 1]]
                fn = -fn
        except Exception:
            pass                                        # a surface without parameters: keep it
        n = np.zeros_like(p)
        for k in range(3):
            np.add.at(n, t[:, k], fn)
        n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
        out.append((p, t, n))
    return out


def _shape_arrays(shape, tolerance):
    parts = _face_arrays(shape, tolerance)
    if not parts:
        return None
    pts, tris, nrm, base = [], [], [], 0
    for p, t, n in parts:
        pts.append(p)
        tris.append(t + base)
        nrm.append(n)
        base += len(p)
    p = np.concatenate(pts)
    n = np.concatenate(nrm)
    return _to_gltf(p), np.concatenate(tris), np.stack([n[:, 0], n[:, 2], -n[:, 1]], axis=1)


def _mesh_arrays(mesh):
    pts, tris = mesh.Topology
    p = np.array([(v.x, v.y, v.z) for v in pts])
    return _to_gltf(p), np.array(tris, dtype=np.uint32), None


def _rgba(colour):
    c = colour.lstrip("#")
    return [int(c[i:i + 2], 16) / 255.0 for i in (0, 2, 4)] + [1.0]


_AXES = np.array([[1.0, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, -1.0, 0.0]])    # (x, y, z) -> (x, z, -y)


def _gltf_matrix(m):
    """A 4 x 4 transform in the model's frame (mm) as glTF's column-major list (Y up, metres)."""
    out = np.eye(4)
    out[:3, :3] = _AXES @ np.asarray(m)[:3, :3] @ _AXES.T
    out[:3, 3] = _AXES @ np.asarray(m)[:3, 3] * MM
    return [float(v) for v in out.T.reshape(-1)]


def gltf_vector(v):
    """A direction in the model's frame in glTF's axes."""
    return [float(c) for c in _AXES @ np.asarray(v, dtype=float)]


def write(path, parts, tolerance=0.3, title="robot", frames=(), extras=None):
    """parts: [(name, shape_or_mesh, "#rrggbb", group)], or with a fifth item, the name of a frame
    the part's geometry is given in. frames: [(name, parent frame or None, 4 x 4 transform in the
    parent's frame in mm, extras dict)], parents first; three.js puts a node's extras in its
    userData. extras: the scene's (gltf.scene.userData). Writes path; returns triangles written."""
    gltf = {"asset": {"version": "2.0", "generator": "robotics-wiki glb_writer.py"},
            "scene": 0, "scenes": [{"name": title, "nodes": []}], "nodes": [], "meshes": [],
            "materials": [], "accessors": [], "bufferViews": [], "buffers": []}
    if extras:
        gltf["scenes"][0]["extras"] = extras
    blob = bytearray()
    materials = {}
    total = 0
    frame_index = {}
    for name, parent, m, frame_extras in frames:
        node = {"name": name, "matrix": _gltf_matrix(m), "extras": frame_extras or {}}
        gltf["nodes"].append(node)
        frame_index[name] = len(gltf["nodes"]) - 1
        if parent is None:
            gltf["scenes"][0]["nodes"].append(frame_index[name])
        else:
            gltf["nodes"][frame_index[parent]].setdefault("children", []).append(frame_index[name])

    def view(data, target):
        while len(blob) % 4:
            blob.append(0)
        gltf["bufferViews"].append({"buffer": 0, "byteOffset": len(blob), "byteLength": len(data), "target": target})
        blob.extend(data)
        return len(gltf["bufferViews"]) - 1

    def accessor(arr, kind, ctype, target, minmax=False):
        v = view(arr.tobytes(), target)
        acc = {"bufferView": v, "componentType": ctype, "count": int(arr.shape[0]), "type": kind}
        if minmax:
            acc["min"] = arr.min(axis=0).tolist()
            acc["max"] = arr.max(axis=0).tolist()
        gltf["accessors"].append(acc)
        return len(gltf["accessors"]) - 1

    for name, obj, colour, group, *frame in parts:
        is_mesh = hasattr(obj, "Topology") and not hasattr(obj, "tessellate")
        arrays = _mesh_arrays(obj) if is_mesh else _shape_arrays(obj, tolerance)
        if arrays is None:
            continue
        p, t, n = arrays
        if colour not in materials:
            gltf["materials"].append({"name": colour, "pbrMetallicRoughness": {
                "baseColorFactor": _rgba(colour), "metallicFactor": 0.0, "roughnessFactor": 0.7}})
            materials[colour] = len(gltf["materials"]) - 1
        attrs = {"POSITION": accessor(p.astype(np.float32), "VEC3", 5126, 34962, minmax=True)}
        if n is not None:
            attrs["NORMAL"] = accessor(n.astype(np.float32), "VEC3", 5126, 34962)
        idx = accessor(t.reshape(-1).astype(np.uint32), "SCALAR", 5125, 34963)
        gltf["meshes"].append({"name": name, "primitives": [{"attributes": attrs, "indices": idx,
                                                             "material": materials[colour]}]})
        gltf["nodes"].append({"name": name, "mesh": len(gltf["meshes"]) - 1, "extras": {"group": group}})
        if frame and frame[0] is not None:
            gltf["nodes"][frame_index[frame[0]]].setdefault("children", []).append(len(gltf["nodes"]) - 1)
        else:
            gltf["scenes"][0]["nodes"].append(len(gltf["nodes"]) - 1)
        total += len(t)

    while len(blob) % 4:
        blob.append(0)
    gltf["buffers"].append({"byteLength": len(blob)})
    js = json.dumps(gltf, separators=(",", ":")).encode("utf-8")
    js += b" " * ((4 - len(js) % 4) % 4)
    with open(path, "wb") as f:
        f.write(struct.pack("<III", 0x46546C67, 2, 12 + 8 + len(js) + 8 + len(blob)))
        f.write(struct.pack("<II", len(js), 0x4E4F534A))
        f.write(js)
        f.write(struct.pack("<II", len(blob), 0x004E4942))
        f.write(bytes(blob))
    return total
