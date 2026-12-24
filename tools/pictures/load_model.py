"""Load a robot's model, pose it, and give what a viewer sees of it: metres, front +x, up +z, on the floor.

render_robots.py takes its triangles by colour, make_3d.py its parts and joints. MuJoCo reads MJCF and URDF, xacro turns a .xacro into a URDF,
pycollada reads the DAE meshes of a URDF, and cascadio reads STEP.
"""

from __future__ import annotations

import colorsys
import re
import sys
import tempfile
from copy import deepcopy
from fnmatch import fnmatchcase
from pathlib import Path
from typing import Callable, Iterator, NamedTuple
from xml.dom import minidom
from xml.etree import ElementTree

import mujoco
import numpy as np
import trimesh
from numpy.polynomial import Polynomial

PRINTED = "#ff660f"
DARKEST = 0.2  # black loses its shape in the picture
MOST_STL_TRIANGLES = 200_000  # MuJoCo refuses an STL with more
AXES = {"+x": (1, 0, 0), "-x": (-1, 0, 0), "+y": (0, 1, 0), "-y": (0, -1, 0), "+z": (0, 0, 1), "-z": (0, 0, -1)}


class Part(NamedTuple):
    names: tuple[str, ...]  # what models.yaml may call it
    colour: tuple[float, float, float]  # the model's own
    shape: str  # parts of one shape have the same points and triangles
    points: np.ndarray  # as the shape has them
    triangles: np.ndarray
    turn: np.ndarray  # 3 x 3 and 3 numbers: from the shape to the place in the posed robot
    shift: np.ndarray
    body: int = 0  # MuJoCo's number of the body that the part belongs to

    @property
    def placed(self) -> np.ndarray:
        return self.points @ self.turn.T + self.shift


class Look(NamedTuple):
    colour: tuple[float, float, float]
    metal: bool


class Robot(NamedTuple):
    """The posed robot. `turn` and `shift` bring a place in the model to front +x, up +z, the middle over 0 and the feet on the floor."""

    parts: list[tuple[Look, Part]]
    turn: np.ndarray
    shift: np.ndarray
    compiled: mujoco.MjModel | None  # None for CAD, which has no joints
    data: mujoco.MjData | None


def load(model: dict, file: Path) -> dict[Look, tuple[np.ndarray, np.ndarray]]:
    """The robot's triangles by colour."""
    robot = load_robot(model, file)
    by_look: dict[Look, list[Part]] = {}
    for key, part in robot.parts:
        by_look.setdefault(key, []).append(part)
    return {key: joined(same, robot) for key, same in by_look.items()}


def load_robot(model: dict, file: Path) -> Robot:
    compiled, data = (None, None) if model["format"] == "step" else posed(model, file)
    parts = list(step_parts(file) if compiled is None else mujoco_parts(model, compiled, data))
    leave_out, colours, split, cut = model.get("leave_out", []), model.get("colours", {}), model.get("split", []), model.get("cut", {})
    parts = [piece for part in parts for piece in (pieces(part) if any(fits(pattern, part) for pattern in split) else [part])]
    whole = parts
    parts = [part for part in parts if not any(fits(pattern, part) for pattern in leave_out)]
    if not parts:
        raise RuntimeError("nothing is left to draw: look at `groups` and `leave_out`")

    front, up = (np.array(AXES[model.get(key, usual)], float) for key, usual in (("front", "+x"), ("up", "+z")))
    turn = np.stack([front, np.cross(up, front), up])
    ends = np.array([end for part in parts for end in ends_of(part.placed @ turn.T)])
    low, high = ends.min(0), ends.max(0)
    shift = -np.array([(low[0] + high[0]) / 2, (low[1] + high[1]) / 2, low[2]])
    parts = [slab for part in parts for slab in slabs(part, next((where for pattern, where in cut.items() if fits(pattern, part)), None), turn, shift)]

    known = whole + parts
    for pattern in [*split, *leave_out, *cut, *colours]:  # a name written wrongly must not pass unseen
        if not any(fits(pattern, part) for part in known):
            raise RuntimeError(f"no part is called '{pattern}'. There are: {', '.join(sorted({name for part in known for name in part.names}))}")
    return Robot([(look(colours, part), part) for part in parts], turn, shift, compiled, data)


def slabs(part: Part, where: list | None, turn: np.ndarray, shift: np.ndarray) -> Iterator[Part]:
    """The part cut across an axis of the posed robot, such as a chest that is half white and half black. The lowest slab is called <name>|1."""
    if where is None:
        yield part
        return
    axis, *places = where
    row = "xyz".index(axis)
    normal, start = turn[row] @ part.turn, turn[row] @ part.shift + shift[row]  # the axis as the shape has it
    borders = [-np.inf, *places, np.inf]
    for number, (low, high) in enumerate(zip(borders, borders[1:]), 1):
        points, triangles = part.points, part.triangles
        for way, border in ((1, low), (-1, high)):
            if np.isfinite(border) and len(triangles):
                points, triangles, _ = trimesh.intersections.slice_faces_plane(points, triangles, way * normal, normal * (border - start))
        if len(triangles):
            names = part.names + tuple(f"{name}|{number}" for name in part.names)
            yield part._replace(names=names, shape=f"{part.shape} at {part.shift.round(4).tolist()} slab {number}", points=points, triangles=triangles)


def pieces(part: Part) -> Iterator[Part]:
    """The loose pieces of one mesh, such as a motor and its holder. The one with the most surface is called <name>/1."""
    _, same = np.unique(np.round(part.points, 6), axis=0, return_inverse=True)  # an STL has each corner once for every triangle
    joined_corners = same.reshape(-1)[part.triangles]
    edges = np.concatenate([joined_corners[:, :2], joined_corners[:, 1:]])
    groups = trimesh.graph.connected_components(edges, nodes=np.arange(same.max() + 1), engine="networkx")
    group_of = np.empty(same.max() + 1, int)
    for number, group in enumerate(groups):
        group_of[group] = number
    group_of = group_of[joined_corners[:, 0]]
    corners = part.points[part.triangles]
    surface = np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1)
    largest_first = np.argsort(-np.bincount(group_of, surface, len(groups)), kind="stable")
    for number, group in enumerate(largest_first, 1):
        used, triangles = np.unique(part.triangles[group_of == group], return_inverse=True)
        if len(used):
            names = part.names + tuple(f"{name}/{number}" for name in part.names)
            yield part._replace(names=names, shape=f"{part.shape} piece {number}", points=part.points[used], triangles=triangles.reshape(-1, 3))


def ends_of(points: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    return points.min(0), points.max(0)


def joined(parts: list[Part], robot: Robot) -> tuple[np.ndarray, np.ndarray]:
    starts = np.cumsum([0, *(len(part.points) for part in parts[:-1])])
    points = np.concatenate([part.placed for part in parts]) @ robot.turn.T + robot.shift
    return points, np.concatenate([part.triangles + start for part, start in zip(parts, starts)])


# ---- colours ----


def fits(pattern: str, part: Part) -> bool:
    return any(fnmatchcase(name, pattern) for name in part.names)


def look(colours: dict[str, str], part: Part) -> Look:
    for pattern, wanted in colours.items():
        if fits(pattern, part):
            code, _, kind = (PRINTED if wanted == "printed" else wanted).partition(" ")
            if not re.fullmatch(r"#[0-9a-f]{6}", code) or kind not in ("", "metal"):
                raise RuntimeError(f"the colour '{wanted}' is neither 'printed' nor '#rrggbb', with or without ' metal'")
            return Look(tuple(int(code[i : i + 2], 16) / 255 for i in (1, 3, 5)), kind == "metal")
    hue, saturation, value = colorsys.rgb_to_hsv(*part.colour)
    if value < DARKEST:
        return Look((DARKEST, DARKEST + 0.01, DARKEST + 0.03), False)
    return Look(tuple(round(channel, 3) for channel in colorsys.hsv_to_rgb(hue, saturation, value)), False)


# ---- MJCF and URDF ----


def compile_model(model: dict, file: Path) -> mujoco.MjModel:
    with tempfile.TemporaryDirectory() as scratch:
        if model["format"] == "urdf":
            file = readable_urdf(file, model, Path(scratch))
        if file.suffix in (".xml", ".urdf"):
            spec = mujoco.MjSpec.from_file(str(file))
        else:  # MuJoCo goes by the ending and does not know .mjcf
            spec = mujoco.MjSpec.from_string(file.read_text(encoding="utf-8"))
            spec.modelfiledir = str(file.parent)
        mend_mesh_paths(spec, file)
        lighten_heavy_meshes(spec, file.parent, Path(scratch))
        for mesh in spec.meshes:
            if "/dae-" in mesh.file:  # one colour of a mesh is often an open surface, which has no volume
                mesh.inertia = mujoco.mjtMeshInertia.mjMESH_INERTIA_SHELL
        return spec.compile()


def mujoco_parts(model: dict, compiled: mujoco.MjModel, data: mujoco.MjData) -> Iterator[Part]:
    groups = model.get("groups", [1, 2])
    drawn = set()
    for geom in range(compiled.ngeom):
        kind, material = compiled.geom_type[geom], compiled.geom_matid[geom]
        colour = compiled.mat_rgba[material] if material >= 0 else compiled.geom_rgba[geom]
        if compiled.geom_group[geom] not in groups or kind in (mujoco.mjtGeom.mjGEOM_PLANE, mujoco.mjtGeom.mjGEOM_HFIELD) or colour[3] < 0.05:
            continue
        mesh = compiled.geom_dataid[geom] if kind == mujoco.mjtGeom.mjGEOM_MESH else -1
        named = [("GEOM", geom), ("BODY", compiled.geom_bodyid[geom]), ("MATERIAL", material), ("MESH", mesh)]
        names = tuple(name for what, number in named if number >= 0 and (name := mujoco.mj_id2name(compiled, getattr(mujoco.mjtObj, f"mjOBJ_{what}"), number)))
        if mesh >= 0:  # the same mesh in the same place, once to be seen and once for collisions, would flicker black in the picture
            spot = mesh, *np.round(data.geom_xpos[geom], 5), *np.round(data.geom_xmat[geom], 3)
            if spot in drawn:
                continue
            drawn.add(spot)
        points, triangles = mesh_of(compiled, mesh) if mesh >= 0 else plain_shape(kind, compiled.geom_size[geom])
        shape = f"mesh {mesh}" if mesh >= 0 else f"plain {kind} {compiled.geom_size[geom].tolist()}"
        place = data.geom_xmat[geom].reshape(3, 3).copy(), data.geom_xpos[geom].copy()
        yield Part(names, tuple(float(channel) for channel in colour[:3]), shape, points, triangles, *place, int(compiled.geom_bodyid[geom]))


def readable_urdf(file: Path, model: dict, scratch: Path) -> Path:
    """A copy with real paths in place of package://, which MuJoCo does not know, and with the visual shapes kept, which it drops."""
    file = file.resolve()  # xacro reads a relative path from the folder of the file that names it
    top = top_of(file)

    def folder_of(name: str) -> str:
        packages = model.get("packages", {})
        found = [top / packages[name]] if name in packages else [top] if (top / "package.xml").is_file() and not (top / name).exists() else sorted(top.rglob(name))
        folder = next((path for path in found if path.is_dir()), None)
        if folder is None:
            raise RuntimeError(f"no folder for the package {name}: name it in `packages`")
        return folder.as_posix()

    text = expanded(file, folder_of, model.get("arguments", {})) if file.suffix == ".xacro" else file.read_text(encoding="utf-8", errors="replace")
    text = re.sub(r"package://([^/\"]+)/", lambda match: folder_of(match[1]) + "/", text)
    text = re.sub(r'filename="(?:file://)?([^"]+)"', lambda match: f'filename="{file_beside(file, match[1], top)}"', text)
    # strippath: keep the folders. The rest lets a model load whose masses are missing or odd
    settings = 'strippath="false" discardvisual="false" fusestatic="false" balanceinertia="true" boundmass="0.001" boundinertia="0.000001"'
    text = re.sub(r"<mujoco>.*?</mujoco>|<!--.*?-->", "", text, flags=re.S)
    if 0 not in model.get("groups", [1, 2]):  # collision shapes are not drawn, and their files are often of a kind that MuJoCo cannot read
        text = re.sub(r"<collision\b[^>]*/>|<collision\b.*?</collision>", "", text, flags=re.S)
    text = re.sub(r"<robot\b[^>]*>", lambda match: f"{match[0]}<mujoco><compiler {settings}/></mujoco>", text, count=1)
    text = without_repeats(text)
    if re.search(r'\.dae"', text, re.I):
        text = with_dae_as_stl(text, scratch)
    copy = scratch / "robot.urdf"
    copy.write_text(text, encoding="utf-8")
    return copy


def without_repeats(text: str) -> str:
    """A joint may name its limit twice. ROS takes the first one, MuJoCo refuses the file."""
    robot = ElementTree.fromstring(text)
    repeats = [(joint, each) for joint in robot.iter("joint") for each in joint if joint.find(each.tag) is not each]
    for joint, each in repeats:
        joint.remove(each)
    return ElementTree.tostring(robot, encoding="unicode") if repeats else text


def with_dae_as_stl(text: str, scratch: Path) -> str:
    """The URDF with each DAE mesh as one STL for every colour in it, because MuJoCo reads no DAE and gives a mesh one colour."""
    robot = ElementTree.fromstring(text)
    ready: dict[str, list[tuple[Path, str | None]]] = {}
    for link in robot.iter("link"):
        for shape in [each for each in link if each.tag in ("visual", "collision")]:
            mesh = shape.find("geometry/mesh")
            if mesh is None or not (name := mesh.get("filename", "")).lower().endswith(".dae"):
                continue
            if name not in ready:
                ready[name] = stl_by_colour(Path(name), scratch / f"dae-{len(ready)}")
            place = list(link).index(shape)
            link.remove(shape)
            for file, colour in reversed(ready[name]):
                piece = deepcopy(shape)
                piece.find("geometry/mesh").set("filename", file.as_posix())
                if colour:  # the colours in the mesh are finer than the one that the URDF may give to all of it
                    for old in piece.findall("material"):
                        piece.remove(old)
                    ElementTree.SubElement(ElementTree.SubElement(piece, "material", name=colour), "color", rgba=colour)
                link.insert(place, piece)
    return ElementTree.tostring(robot, encoding="unicode")


def stl_by_colour(file: Path, folder: Path) -> list[tuple[Path, str | None]]:
    """An STL in metres for each material of a DAE, called <file>-<material>, and its colour as a URDF writes it. None: it names no colour."""
    import collada

    unread = [collada.common.DaeUnsupportedError, collada.common.DaeBrokenRefError, collada.common.DaeMalformedError]
    scene = collada.Collada(str(file), ignore=unread)
    found: dict[str, tuple[str | None, list[np.ndarray]]] = {}
    for geometry in scene.scene.objects("geometry") if scene.scene else []:
        for surface in geometry.primitives():
            if isinstance(surface, collada.polylist.BoundPolylist):
                surface = surface.triangleset()
            if not isinstance(surface, collada.triangleset.BoundTriangleSet) or not len(surface):  # lines have no surface
                continue
            material = surface.material
            shade = getattr(getattr(material, "effect", None), "diffuse", None)
            if isinstance(shade, collada.material.Map):
                print(f"{file.name}: the picture on {material.name or material.id} is not read. Give its colour in `colours`", file=sys.stderr)
            colour = " ".join(f"{float(channel):.4g}" for channel in shade[:3]) + " 1" if isinstance(shade, tuple) else None
            name = re.sub(r"\W+", "-", str(getattr(material, "name", None) or getattr(material, "id", None) or "plain"))
            # a URDF takes the unit of a DAE and leaves its up_axis aside, as RViz does
            found.setdefault(name, (colour, []))[1].append(surface.vertex[surface.vertex_index].reshape(-1, 3) * (scene.assetInfo.unitmeter or 1))
    if not found:
        raise RuntimeError(f"{file.name} has no surface that can be read")
    folder.mkdir()
    made = []
    for name, (colour, corners) in found.items():
        points = np.concatenate(corners)
        stl = folder / f"{file.stem}-{name}.stl"
        trimesh.Trimesh(points, np.arange(len(points)).reshape(-1, 3), process=False).export(stl)
        made.append((stl, colour))
    return made


def top_of(file: Path) -> Path:
    return next(folder for folder in file.resolve().parents if (folder / ".git").exists())


def file_beside(file: Path, name: str, top: Path) -> str:
    """The path of a mesh or a part of the model, named from the model's folder or in full. When it is wrong, the only file with this name in the repository."""
    wanted = (file.parent / name).resolve()
    if not wanted.is_file() and len(found := list(top.rglob(wanted.name))) == 1:
        wanted = found[0]
    return wanted.as_posix()


def expanded(file: Path, folder_of: Callable[[str], str], arguments: dict[str, str]) -> str:
    """The URDF that a .xacro describes. xacro works out sums, but runs no code of the repository."""
    import xacro
    from xacro import substitution_args

    # $(find package) asks an installed ROS: answer it from the repository
    substitution_args._eval_find = substitution_args._eval_dict["find"] = folder_of
    named, parse = xacro.get_include_files, xacro.parse
    xacro.get_include_files = lambda *words: (file_beside(file, name, top_of(file)) for name in named(*words))  # a wrong path, as for a mesh
    xacro.parse = lambda *words, **more: with_prefixes(parse(*words, **more))
    try:
        return xacro.process_file(str(file), mappings={name: str(value) for name, value in arguments.items()}).toxml()
    except (xacro.XacroException, substitution_args.SubstitutionException) as problem:
        raise RuntimeError(f"{file.name}: {problem}") from problem
    finally:
        xacro.get_include_files, xacro.parse = named, parse


def with_prefixes(document: minidom.Document) -> minidom.Document:
    """Files from before 2014 write <property> for <xacro:property>. The xacro of today passes over such a line without a word."""
    for name, needs in {"property": "name", "macro": "params", "include": "filename", "insert_block": "name", "if": "value", "unless": "value"}.items():
        for element in document.getElementsByTagName(name):
            if element.getAttribute(needs):
                element.tagName = element.nodeName = f"xacro:{name}"
    return document


def mend_mesh_paths(spec: mujoco.MjSpec, file: Path) -> None:
    """An MJCF may name a folder that its repository does not have. The copy of a URDF is mended before."""
    for mesh in spec.meshes:
        path = Path(spec.meshdir or "", mesh.file)
        if mesh.file and not (file.parent / path).is_file():
            mesh.name = mesh.name or path.stem
            mesh.file = file_beside(file, path.as_posix(), top_of(file))


def lighten_heavy_meshes(spec: mujoco.MjSpec, folder: Path, scratch: Path) -> None:
    for number, mesh in enumerate(spec.meshes):
        file = Path(folder, spec.meshdir or "", mesh.file)
        if not mesh.file or file.suffix.lower() != ".stl" or not file.is_file() or file.stat().st_size <= 84 + 50 * MOST_STL_TRIANGLES:
            continue
        # trimesh joins the vertices of an STL as it loads it: without that the part tears
        light = trimesh.load_mesh(file).simplify_quadric_decimation(face_count=MOST_STL_TRIANGLES * 3 // 4)
        light.export(scratch / f"light-{number}.stl")
        mesh.name = mesh.name or file.stem
        mesh.file = (scratch / f"light-{number}.stl").as_posix()


def posed(model: dict, file: Path) -> tuple[mujoco.MjModel, mujoco.MjData]:
    compiled = compile_model(model, file)
    data = mujoco.MjData(compiled)
    if keyframe := model.get("keyframe"):
        number = mujoco.mj_name2id(compiled, mujoco.mjtObj.mjOBJ_KEY, keyframe)
        if number < 0:
            raise RuntimeError(f"the model has no keyframe '{keyframe}'")
        mujoco.mj_resetDataKeyframe(compiled, data, number)
    given = {joint_number(compiled, joint): value for joint, value in model.get("pose", {}).items()}
    for joint, value in given.items():
        data.qpos[compiled.jnt_qposadr[joint]] = value
    for follower, (leader, curve) in couplings(compiled, set(given)).items():
        if follower not in given:
            data.qpos[compiled.jnt_qposadr[follower]] = curve(data.qpos[compiled.jnt_qposadr[leader]])
    if given and np.any(compiled.eq_active0 & (compiled.eq_type == mujoco.mjtEq.mjEQ_CONNECT)):
        close_linkages(compiled, data, set(given))
    mujoco.mj_forward(compiled, data)
    return compiled, data


def close_linkages(compiled: mujoco.MjModel, data: mujoco.MjData, held: set[int]) -> None:
    """Move the joints that `pose` does not name until the rods of a linkage meet again, such as those under a head on six rods."""
    still = [dof for dof in range(compiled.nv) if compiled.dof_jntid[dof] in held]
    for _ in range(100):
        mujoco.mj_forward(compiled, data)
        slopes = np.zeros((data.nefc, compiled.nv))
        if mujoco.mj_isSparse(compiled):
            mujoco.mju_sparse2dense(slopes, data.efc_J, data.efc_J_rownnz, data.efc_J_rowadr, data.efc_J_colind)
        else:
            slopes[:] = data.efc_J.reshape(slopes.shape)
        apart, slopes = data.efc_pos[: data.ne], slopes[: data.ne]  # the rows of the couplings come first
        if np.abs(apart).max() < 1e-5:
            return
        slopes[:, still] = 0
        step = -np.linalg.lstsq(slopes, apart, rcond=1e-6)[0]
        mujoco.mj_integratePos(compiled, data.qpos, step * min(1, 0.3 / np.abs(step).max()), 1)
    raise RuntimeError(f"with this pose the linkage stays {np.abs(apart).max() * 1000:.1f} mm open")


def joint_number(compiled: mujoco.MjModel, joint: str) -> int:
    number = mujoco.mj_name2id(compiled, mujoco.mjtObj.mjOBJ_JOINT, joint)
    if number < 0:
        known = [mujoco.mj_id2name(compiled, mujoco.mjtObj.mjOBJ_JOINT, each) or "?" for each in range(compiled.njnt)]
        raise RuntimeError(f"no joint is called '{joint}'. There are: {', '.join(known)}")
    return number


def couplings(compiled: mujoco.MjModel, leaders: set[int]) -> dict[int, tuple[int, Polynomial]]:
    """The joints that follow another one, such as the second finger of a gripper: follower -> its leader, and its value from the leader's.
    `leaders` are joints that somebody moves: a coupling is turned round when it would make one of them follow."""
    found: dict[int, tuple[int, Polynomial]] = {}
    for number in range(compiled.neq):
        follower, leader = int(compiled.eq_obj1id[number]), int(compiled.eq_obj2id[number])
        if compiled.eq_type[number] != mujoco.mjtEq.mjEQ_JOINT or not compiled.eq_active0[number] or leader < 0:
            continue
        rest = compiled.qpos0[compiled.jnt_qposadr[[follower, leader]]]
        curve = (Polynomial(compiled.eq_data[number][:5])(Polynomial([-rest[1], 1])) + rest[0]).trim()
        if follower in leaders and leader not in leaders:
            if curve.degree() != 1:
                raise RuntimeError(f"the coupling of {mujoco.mj_id2name(compiled, mujoco.mjtObj.mjOBJ_JOINT, follower)} cannot be turned round: name its leader")
            start, slope = curve.coef
            follower, leader, curve = leader, follower, Polynomial([-start / slope, 1 / slope])
        found.setdefault(follower, (leader, curve))
    for follower in found:  # a leader may follow a third joint
        for _ in found:
            leader, curve = found[follower]
            if leader not in found or found[leader][0] == follower:
                break
            above, first = found[leader]
            found[follower] = above, curve(first)
    return found


def mesh_of(compiled: mujoco.MjModel, mesh: int) -> tuple[np.ndarray, np.ndarray]:
    point, triangle = compiled.mesh_vertadr[mesh], compiled.mesh_faceadr[mesh]
    return compiled.mesh_vert[point : point + compiled.mesh_vertnum[mesh]].astype(float), compiled.mesh_face[triangle : triangle + compiled.mesh_facenum[mesh]]


def plain_shape(kind: int, size: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    shapes = mujoco.mjtGeom
    if kind == shapes.mjGEOM_BOX:
        made = trimesh.creation.box(extents=2 * size)
    elif kind == shapes.mjGEOM_CYLINDER:
        made = trimesh.creation.cylinder(radius=size[0], height=2 * size[1], sections=96)
    elif kind == shapes.mjGEOM_CAPSULE:
        made = trimesh.creation.capsule(radius=size[0], height=2 * size[1], count=[48, 48])
        made.apply_translation([0, 0, -made.bounds.mean(0)[2]])  # some versions of trimesh start it at 0
    elif kind in (shapes.mjGEOM_SPHERE, shapes.mjGEOM_ELLIPSOID):
        made = trimesh.creation.icosphere(subdivisions=4)
        made.apply_scale(size[0] if kind == shapes.mjGEOM_SPHERE else size)
    else:
        raise RuntimeError(f"a geom of the kind {shapes(kind).name} cannot be drawn: put its name in `leave_out`")
    return np.asarray(made.vertices, float), np.asarray(made.faces)


# ---- CAD ----


def step_parts(file: Path) -> Iterator[Part]:
    import cascadio

    with tempfile.TemporaryDirectory() as scratch:
        glb = Path(scratch) / "robot.glb"
        cascadio.step_to_glb(str(file), str(glb), 0.05, 0.3)  # 0.05 mm and 0.3 rad off the true surface
        scene = trimesh.load_scene(glb)
    for node in scene.graph.nodes_geometry:
        place, name = scene.graph[node]
        mesh = scene.geometry[name]
        colour = getattr(getattr(mesh.visual, "material", None), "baseColorFactor", None)
        colour = (0.7, 0.7, 0.7) if colour is None else tuple(float(channel) / 255 for channel in colour[:3])
        yield Part((name,), colour, f"cad {name}", np.asarray(mesh.vertices, float), np.asarray(mesh.faces), place[:3, :3], place[:3, 3])
