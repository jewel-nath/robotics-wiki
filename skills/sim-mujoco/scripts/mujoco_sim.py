"""MuJoCo helpers for a wheeled robot: locks, wheel loads, contact geometry, viewer, video.

    import mujoco_sim as ms
    spec = ms.spec_from_xml(xml)          # an MjSpec: add a test's scene, then spec.compile()
    ms.lock(spec, "wheel_L")              # brake a wheel before compiling

Written for a robot whose wheels are bodies named wheel_* (drive) and caster_* (passive),
the convention of these helpers; pass other prefixes to
wheels() if a model names them differently. Needs mujoco, numpy, Pillow; recording needs
ffmpeg on the PATH.
"""

import math
import shutil
import subprocess
import time
import weakref

import mujoco
import numpy as np

G = 9.81
WHEEL_PREFIXES = ("wheel_", "caster_")


def spec_from_xml(xml):
    """The robot as an MjSpec, for a test to add its own scene to before compiling."""
    return mujoco.MjSpec.from_string(xml)


def lock(spec, joint, at=0.0):
    """Hold a joint at a fixed angle: a brake on a wheel, or a swivel pinned. The angle
    stays editable after compiling, as model.eq("lock_" + joint).data[0]."""
    eq = spec.add_equality(type=mujoco.mjtEq.mjEQ_JOINT, name="lock_" + joint, name1=joint)
    eq.data[0] = at


def wheel_joints(spec, prefixes=WHEEL_PREFIXES):
    """The names of a spec's joints that belong to wheels, in prefix order."""
    names = [j.name for j in spec.joints]
    return [n for p in prefixes for n in names if n.startswith(p)]


# Each model's wheel bodies and the wheel each geom is on, read once: tests ask every step.
_WHEELS = weakref.WeakKeyDictionary()


def _wheel_table(model, prefixes):
    cached = _WHEELS.get(model)
    if cached is None or cached[0] != prefixes:
        names = tuple(model.body(i).name for i in range(model.nbody))
        found = tuple(n for n in names if n.startswith(prefixes))
        wheel_of = tuple(names[b] if names[b] in found else None for b in model.geom_bodyid)
        cached = _WHEELS[model] = (prefixes, found, wheel_of)
    return cached[1], cached[2]


def wheels(model, prefixes=WHEEL_PREFIXES):
    """The bodies the robot stands on."""
    return _wheel_table(model, prefixes)[0]


def wheel_loads(model, data, prefixes=WHEEL_PREFIXES):
    """Normal force on each wheel body from whatever it stands on, N."""
    found, wheel_of = _wheel_table(model, prefixes)
    loads = dict.fromkeys(found, 0.0)
    force = np.zeros(6)
    ends = data.contact.geom
    for i in range(data.ncon):
        on = [wheel_of[g] for g in ends[i] if wheel_of[g] is not None]
        if on:
            mujoco.mj_contactForce(model, data, i, force)
            for body in on:
                loads[body] += force[0]
    return loads


def wheel_contacts(model, data, prefixes=WHEEL_PREFIXES):
    """Where each wheel touches whatever it stands on: one mean point per wheel body."""
    names = wheels(model, prefixes)
    touch = {}
    for i in range(data.ncon):
        c = data.contact[i]
        for g in (c.geom1, c.geom2):
            body = model.body(model.geom_bodyid[g]).name
            if body in names:
                touch.setdefault(body, []).append(c.pos.copy())
    return {b: np.mean(p, axis=0) for b, p in touch.items()}


def _turn(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def hull(points):
    """Convex hull of 2D points, counter-clockwise."""
    pts = sorted(map(tuple, points))

    def half(seq):
        out = []
        for p in seq:
            while len(out) >= 2 and _turn(out[-2], out[-1], p) <= 0:
                out.pop()
            out.append(p)
        return out
    lower, upper = half(pts), half(reversed(pts))
    return [np.array(p) for p in lower[:-1] + upper[:-1]]


def exit_distance(c, u, poly):
    """How far a ray from c along u runs before leaving the polygon."""
    best = math.inf
    for a, b in zip(poly, poly[1:] + poly[:1]):
        e, d = b - a, a - c
        det = -u[0] * e[1] + e[0] * u[1]
        if abs(det) < 1e-12:
            continue
        t = (-d[0] * e[1] + e[0] * d[1]) / det
        s = (u[0] * d[1] - d[0] * u[1]) / det
        if t > 0 and -1e-9 <= s <= 1 + 1e-9:
            best = min(best, t)
    return best


def heading(deg):
    """A unit vector on the floor: 0 forward, 90 to the robot's left."""
    a = math.radians(deg)
    return np.array([math.cos(a), math.sin(a)])


def up(data, body="chassis"):
    """A body's own up axis, in the world."""
    return data.body(body).xmat.reshape(3, 3)[:, 2].copy()


def angle_between(a, b):
    return math.degrees(math.acos(max(-1.0, min(1.0, float(np.dot(a, b))))))


def axis_quat(axis, deg):
    half = math.radians(deg) / 2.0
    return np.r_[math.cos(half), np.asarray(axis, float) * math.sin(half)]


# A camera is (lookat, distance, azimuth, elevation) or, to follow a body,
# (offset, distance, azimuth, elevation, body_id).
def aim(cam, lookat, distance, azimuth, elevation, track=None):
    cam.lookat[:] = lookat
    cam.distance, cam.azimuth, cam.elevation = distance, azimuth, elevation


def follow(cam, data, camera):
    """Keep a camera on its tracked body, if it has one: the lookat is then an offset from
    that body's origin. MuJoCo's own tracking camera centres on the body's CG and drops the
    offset (seen once: that put a tall robot's head at the top edge of the frame)."""
    if len(camera) > 4 and camera[4] is not None:
        cam.lookat[:] = data.xpos[camera[4]] + np.asarray(camera[0])


def _font(size, bold=False):
    from PIL import ImageFont
    try:
        return ImageFont.truetype("arialbd.ttf" if bold else "arial.ttf", size)
    except OSError:
        return ImageFont.load_default(size=size)


def _draw_overlay(image, title, text):
    """A top-left panel drawn onto a video frame: labels left, values right."""
    from PIL import ImageDraw
    labels, values = title.split("\n"), text.split("\n")
    values += [""] * (len(labels) - len(values))
    k = image.height / 720.0     # sized for 720p, scaled to the frame
    head, body = _font(round(24 * k), bold=True), _font(round(20 * k))
    draw = ImageDraw.Draw(image, "RGBA")
    pad, line, gap = round(12 * k), round(28 * k), round(24 * k)
    label_w = max(draw.textlength(t, font=body) for t in labels[1:] or [""])
    value_w = max(draw.textlength(t, font=body) for t in values)
    width = max(label_w + gap + value_w, draw.textlength(labels[0], font=head)) + 2 * pad
    draw.rectangle((0, 0, width, 2 * pad + line * len(labels)), fill=(20, 24, 30, 170))
    for i, (label, value) in enumerate(zip(labels, values)):
        y = pad + i * line
        draw.text((pad, y), label, font=head if i == 0 else body, fill=(255, 255, 255))
        draw.text((pad + label_w + gap, y), value, font=body, fill=(255, 214, 120))


def record(path, model, data, control, overlay, camera, seconds, decorate=None,
           fps=30, size=(1280, 720)):
    """Render a run offscreen to an H.264 MP4 at true speed, for this many sim seconds.

    control(model, data) runs before every physics step; overlay(data) returns the
    (title, text) pair drawn top-left; camera is aim()'s arguments after the camera.
    """
    from PIL import Image
    if shutil.which("ffmpeg") is None:
        raise SystemExit("recording needs ffmpeg on the PATH")
    w, h = size
    encoder = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", "%dx%d" % (w, h), "-r", str(fps), "-i", "-", "-c:v", "libx264",
         "-pix_fmt", "yuv420p", "-crf", "20", "-movflags", "+faststart", path],
        stdin=subprocess.PIPE)
    cam = mujoco.MjvCamera()
    aim(cam, *camera)
    sim0 = data.time
    try:
        # The model's <visual><global offwidth offheight> must be at least the frame size.
        with mujoco.Renderer(model, h, w) as renderer:
            for frame in range(int(round((seconds - sim0) * fps)) + 1):
                while data.time < sim0 + frame / fps:
                    control(model, data)
                    mujoco.mj_step(model, data)
                follow(cam, data, camera)
                renderer.update_scene(data, camera=cam)
                if decorate is not None:
                    decorate(renderer.scene, data)
                image = Image.fromarray(renderer.render())
                _draw_overlay(image, *overlay(data))
                encoder.stdin.write(image.tobytes())
    except BaseException:
        encoder.kill()
        raise
    encoder.stdin.close()
    if encoder.wait() != 0:
        raise SystemExit("ffmpeg failed writing %s" % path)
    print("wrote", path)


def play(model, data, control, overlay, camera, speed=1.0, close_at=None, decorate=None,
         video=None):
    """Run a test live in the viewer, in real time, until the window is closed.

    Same callbacks as record(). close_at, in sim seconds, closes the window itself (a smoke
    test); with video, an .mp4 path, the run is recorded up to close_at instead.
    """
    import mujoco.viewer
    if video is not None:
        return record(video, model, data, control, overlay, camera, close_at, decorate)
    frame = 1.0 / 60.0
    viewer = mujoco.viewer.launch_passive(model, data, show_left_ui=False, show_right_ui=False)
    aim(viewer.cam, *camera)
    # The sim follows the wall clock, so it plays at true speed even when frames drop.
    wall0, sim0 = time.perf_counter(), data.time
    while viewer.is_running() and (close_at is None or data.time < close_at):
        start = time.perf_counter()
        target = sim0 + (start - wall0) * speed
        with viewer.lock():
            while data.time < target:
                control(model, data)
                mujoco.mj_step(model, data)
            follow(viewer.cam, data, camera)
            title, text = overlay(data)
            if decorate is not None:
                viewer.user_scn.ngeom = 0
                decorate(viewer.user_scn, data)
        # Outside the lock: set_texts takes it too, and would hang the window.
        viewer.set_texts((mujoco.mjtFontScale.mjFONTSCALE_100,
                          mujoco.mjtGridPos.mjGRID_TOPLEFT, title, text))
        viewer.sync()
        time.sleep(max(0.0, frame - (time.perf_counter() - start)))
    viewer.close()
    # Let the viewer's thread release its window before Python tears down, or the exit
    # can crash on Windows.
    time.sleep(1.0)
