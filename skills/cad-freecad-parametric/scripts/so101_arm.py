"""An SO-101 arm posed by its joints, from TheRobotStudio's URDFs (Apache-2.0): the follower, the
follower with its wrist camera, or the leader.

Reads a URDF and its STL meshes as data: no code from them runs. Gives each link's placement for
a set of joint angles, the arm's meshes in millimetres for pictures, and the arm's centre of mass
from the URDF's inertial masses. `frames` does the same forward kinematics with numpy for many
poses at once, for reach and clearance studies. URDF lengths are metres; everything returned is mm.

The files are not here: take them from https://github.com/TheRobotStudio/SO-ARM100, folder Simulation/SO101.
"""
import math
import xml.etree.ElementTree as ET

import FreeCAD as App
import Mesh
import numpy as np

M_TO_MM = 1000.0


def _placement(origin):
    """A URDF <origin>: xyz in metres, rpy fixed-axis roll, pitch, yaw. FreeCAD's
    Rotation(yaw, pitch, roll) is the same Rz * Ry * Rx."""
    xyz = [float(v) * M_TO_MM for v in (origin.get("xyz") if origin is not None else "0 0 0").split()]
    rpy = [math.degrees(float(v)) for v in (origin.get("rpy") if origin is not None else "0 0 0").split()]
    return App.Placement(App.Vector(*xyz), App.Rotation(rpy[2], rpy[1], rpy[0]))


def matrix(placement):
    """A FreeCAD placement as a 4 x 4 numpy matrix."""
    return np.array(placement.toMatrix().A, dtype=float).reshape(4, 4)


def _turns(axis, q):
    """4 x 4 rotations about one unit axis for an array of angles (Rodrigues)."""
    a = np.asarray(axis, dtype=float)
    a = a / np.linalg.norm(a)
    k = np.array([[0.0, -a[2], a[1]], [a[2], 0.0, -a[0]], [-a[1], a[0], 0.0]])
    q = np.asarray(q, dtype=float)[:, None, None]
    out = np.zeros((q.shape[0], 4, 4))
    out[:, :3, :3] = np.eye(3) + np.sin(q) * k + (1.0 - np.cos(q)) * (k @ k)
    out[:, 3, 3] = 1.0
    return out


class SO101:
    def __init__(self, urdf_path, mesh_dir):
        root = ET.parse(str(urdf_path)).getroot()
        self.mesh_dir = mesh_dir
        self.visuals = {}       # link -> [(mesh file name, placement in the link, scale xyz)]
        self.inertia = {}       # link -> (kg, centre of mass in the link, mm)
        for link in root.findall("link"):
            name = link.get("name")
            self.visuals[name] = []
            for vis in link.findall("visual"):
                mesh = vis.find("geometry/mesh")
                if mesh is not None:
                    fname = mesh.get("filename").replace("\\", "/").split("/")[-1]
                    scale = tuple(float(v) for v in mesh.get("scale", "1 1 1").split())
                    self.visuals[name].append((fname, _placement(vis.find("origin")), scale))
            inertial = link.find("inertial")
            if inertial is not None:
                com = _placement(inertial.find("origin")).Base
                self.inertia[name] = (float(inertial.find("mass").get("value")), com)
        self.joints = {}        # child -> (joint, parent, origin, axis, kind, (lower, upper))
        for j in root.findall("joint"):
            axis = j.find("axis")
            lim = j.find("limit")
            self.joints[j.find("child").get("link")] = (
                j.get("name"), j.find("parent").get("link"), _placement(j.find("origin")),
                App.Vector(*[float(v) for v in axis.get("xyz").split()]) if axis is not None else None,
                j.get("type"),
                (float(lim.get("lower")), float(lim.get("upper"))) if lim is not None else None)
        self._cache = {}
        self._origins = {child: matrix(v[2]) for child, v in self.joints.items()}

    def limits(self):
        return {v[0]: v[5] for v in self.joints.values() if v[5] is not None}

    def joint(self, name):
        """A joint's child link and its axis in the child's frame."""
        child = next(c for c, v in self.joints.items() if v[0] == name)
        a = self.joints[child][3]
        return child, np.array([a.x, a.y, a.z])

    def moved_by(self, name):
        """The links a joint moves: its child and every link after it."""
        out, todo = [], [self.joint(name)[0]]
        while todo:
            link = todo.pop()
            out.append(link)
            todo += [c for c, v in self.joints.items() if v[1] == link]
        return out

    def placements(self, angles, base):
        """Each link's placement in the world for joint angles in radians, the base_link at
        `base`. A joint not named in `angles` is at 0."""
        out = {"base_link": base}

        def place(link):
            if link in out:
                return out[link]
            name, parent, origin, axis, kind, _ = self.joints[link]
            turn = App.Rotation()
            if kind == "revolute":
                turn = App.Rotation(axis, math.degrees(angles.get(name, 0.0)))
            out[link] = place(parent).multiply(origin).multiply(App.Placement(App.Vector(), turn))
            return out[link]

        for link in self.visuals:
            place(link)
        return out

    def frames(self, angles, base, count):
        """placements() for `count` poses at once, with numpy: each link's 4 x 4 world matrix (mm)
        as a (count, 4, 4) array. angles maps a joint's name to one angle or `count` angles in
        radians; a joint not named is at 0. base is a FreeCAD placement."""
        out = {"base_link": np.broadcast_to(matrix(base), (count, 4, 4))}

        def place(link):
            if link in out:
                return out[link]
            name, parent, _origin, axis, kind, _ = self.joints[link]
            t = place(parent) @ self._origins[link]
            if kind == "revolute":
                q = np.broadcast_to(np.asarray(angles.get(name, 0.0), dtype=float), (count,))
                t = t @ _turns((axis.x, axis.y, axis.z), q)
            out[link] = t
            return t

        for link in self.visuals:
            place(link)
        return out

    def _mesh(self, fname):
        if fname not in self._cache:
            self._cache[fname] = Mesh.Mesh(str(self.mesh_dir / fname))
        return self._cache[fname].copy()

    @staticmethod
    def _scale(scale):
        s = App.Matrix()
        s.scale(M_TO_MM * scale[0], M_TO_MM * scale[1], M_TO_MM * scale[2])
        return s

    def meshes(self, angles, base):
        """[(link, mesh file name, Mesh.Mesh)] in mm in the world."""
        out = []
        for link, pl in self.placements(angles, base).items():
            for fname, vis, scale in self.visuals.get(link, []):
                m = self._mesh(fname)
                m.transform(pl.multiply(vis).toMatrix().multiply(self._scale(scale)))
                out.append((link, fname, m))
        return out

    def link_meshes(self, link):
        """[(mesh file name, Mesh.Mesh)] of one link in the link's own frame, mm."""
        out = []
        for fname, vis, scale in self.visuals.get(link, []):
            m = self._mesh(fname)
            m.transform(vis.toMatrix().multiply(self._scale(scale)))
            out.append((fname, m))
        return out

    def link_points(self, link):
        """Every vertex of a link's meshes in the link's own frame, mm, as an (n, 3) array."""
        pts = [np.array([(p.x, p.y, p.z) for p in m.Points]) for _f, m in self.link_meshes(link)]
        return np.concatenate(pts) if pts else np.zeros((0, 3))

    def point(self, link, angles, base, local=(0.0, 0.0, 0.0)):
        """A point given in a link's frame (mm), in the world."""
        return self.placements(angles, base)[link].multVec(App.Vector(*local))

    def mass_cg(self, angles, base):
        """The arm's kg and centre of mass (world, mm) from the URDF's inertials."""
        pls = self.placements(angles, base)
        total, moment = 0.0, App.Vector()
        for link, (kg, com) in self.inertia.items():
            total += kg
            moment += pls[link].multVec(com) * kg
        return total, moment * (1.0 / total)
