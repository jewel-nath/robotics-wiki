"""List the drawn parts of a MuJoCo model that cannot collide: they pass through the floor, the robot and the scene.

    python check-colliders.py robot.xml                  each drawn part that its own colliders cover less than half
    python check-colliders.py robot.xml --off forearm    switch a collider off first, to see the check catch it
    python check-colliders.py                            test itself on a small model

A collider is a shape with contype or conaffinity set. A drawn part is any other shape in groups 0 to 2 that is not see-through.
Points are spread over each drawn surface; one counts as covered when a collider of the same rigid body lies within the
tolerance, 2 % of the robot's size. Parts under 5 % of its size are left out. Exit 1 when a part is found: whether it is meant is
yours to say.
"""
import argparse

import mujoco
import numpy as np

POINTS = 200
MESH = mujoco.mjtGeom.mjGEOM_MESH
PLANE = mujoco.mjtGeom.mjGEOM_PLANE

SELF_TEST = """
<mujoco>
  <worldbody>
    <geom type="plane" size="1 1 0.1"/>
    <body name="arm" pos="0 0 0.5"><joint type="hinge" axis="0 1 0"/>
      <geom name="arm_drawn" type="capsule" size="0.03 0.1" contype="0" conaffinity="0"/>
      <geom name="arm_collider" type="box" size="0.03 0.03 0.13" group="3"/>
      <body name="hand" pos="0 0 0.2"><joint type="hinge" axis="1 0 0"/>
        <geom name="hand_drawn" type="box" size="0.04 0.02 0.05" contype="0" conaffinity="0" mass="0.2"/>
      </body>
    </body>
  </worldbody>
</mujoco>"""


def surface_points(model, geom, rng):
    """Points spread over a shape's surface, in its own frame."""
    if model.geom_type[geom] == MESH:
        mesh = model.geom_dataid[geom]
        v0, nv = model.mesh_vertadr[mesh], model.mesh_vertnum[mesh]
        f0, nf = model.mesh_faceadr[mesh], model.mesh_facenum[mesh]
        corners = model.mesh_vert[v0:v0 + nv].astype(float)[model.mesh_face[f0:f0 + nf]]
        area = np.linalg.norm(np.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0]), axis=1)
        pick = corners[rng.choice(nf, POINTS, p=area / area.sum())]
        a, b = rng.random((2, POINTS, 1))
        a, b = np.where(a + b > 1, 1 - a, a), np.where(a + b > 1, 1 - b, b)
        return pick[:, 0] + a * (pick[:, 1] - pick[:, 0]) + b * (pick[:, 2] - pick[:, 0])
    # a simple shape: shoot rays at its middle from all sides
    ways = rng.normal(size=(POINTS, 3))
    ways /= np.linalg.norm(ways, axis=1, keepdims=True)
    far = 2 * model.geom_rbound[geom]
    size, turn = np.ascontiguousarray(model.geom_size[geom]), np.eye(3).ravel()
    hits = [mujoco.mju_rayGeom(np.zeros(3), turn, size, way * far, -way, model.geom_type[geom], None) for way in ways]
    return np.array([way * (far - hit) for way, hit in zip(ways, hits) if hit >= 0])


def with_probe(spec):
    """The model with one tiny loose ball, moved from point to point to measure from."""
    body = spec.worldbody.add_body(name="collider_probe", mocap=True)
    body.add_geom(name="collider_probe", type=mujoco.mjtGeom.mjGEOM_SPHERE, size=[1e-6, 0, 0], contype=0, conaffinity=0,
                  rgba=[0, 0, 0, 0])
    return spec.compile()


def uncovered(model, off=()):
    data = mujoco.MjData(model)
    for name in off:
        model.geom(name).contype = model.geom(name).conaffinity = 0
    mujoco.mj_kinematics(model, data)
    probe = model.geom("collider_probe").id
    rigid = model.body_weldid[model.geom_bodyid]                # shapes that never move against each other
    collides = (model.geom_contype != 0) | (model.geom_conaffinity != 0)
    robot = [g for g in range(model.ngeom) if g != probe and rigid[g] != 0 and model.geom_type[g] != PLANE]
    drawn = [g for g in robot if not collides[g] and model.geom_group[g] <= 2 and shown(model, g)]
    rng = np.random.default_rng(0)
    points = {g: data.geom_xpos[g] + surface_points(model, g, rng) @ data.geom_xmat[g].reshape(3, 3).T for g in drawn}
    points = {g: p for g, p in points.items() if len(p)}
    everything = np.vstack([data.geom_xpos[robot], *points.values()])
    size = np.linalg.norm(np.ptp(everything, axis=0))
    tolerance = 0.02 * size
    found = []
    for g, cloud in points.items():
        span = np.linalg.norm(np.ptp(cloud, axis=0))
        if span < 0.05 * size:
            continue
        own = [c for c in robot if collides[c] and rigid[c] == rigid[g]]
        covered = sum(near(model, data, probe, p, own, tolerance) for p in cloud) / len(cloud)
        if covered < 0.5:
            found.append((model.body(model.geom_bodyid[g]).name, model.geom(g).name or "shape %d" % g, covered, span))
    print("%d drawn parts, %d colliders, robot %.2f m across, tolerance %.0f mm"
          % (len(points), sum(collides[robot]), size, 1000 * tolerance))
    return found


def shown(model, geom):
    material = model.geom_matid[geom]
    return (model.mat_rgba[material] if material >= 0 else model.geom_rgba[geom])[3] > 0


def near(model, data, probe, point, colliders, tolerance):
    data.geom_xpos[probe] = point
    for c in colliders:
        if np.linalg.norm(point - data.geom_xpos[c]) > model.geom_rbound[c] + tolerance:
            continue
        if mujoco.mj_geomDistance(model, data, probe, c, 2 * tolerance, None) <= tolerance:
            return True
    return False


def report(found):
    print("cannot collide: %d" % len(found))
    for body, geom, covered, span in found:
        print("  %-20s %-20s %3.0f %% covered, %4.0f mm long" % (body, geom, 100 * covered, 1000 * span))


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("model", nargs="?")
    parser.add_argument("--off", nargs="*", default=[], metavar="GEOM")
    args = parser.parse_args()
    if args.model:
        found = uncovered(with_probe(mujoco.MjSpec.from_file(args.model)), args.off)
        report(found)
        raise SystemExit(bool(found))
    found = uncovered(with_probe(mujoco.MjSpec.from_string(SELF_TEST)))
    report(found)
    also = uncovered(with_probe(mujoco.MjSpec.from_string(SELF_TEST)), ["arm_collider"])
    ok = [f[0] for f in found] == ["hand"] and [f[0] for f in also] == ["arm", "hand"]
    print("self-test: the hand alone, then the arm too with its collider off:", "ok" if ok else "WRONG")
    raise SystemExit(not ok)


if __name__ == "__main__":
    main()
