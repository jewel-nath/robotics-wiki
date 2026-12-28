# MuJoCo traps and lessons

From three robots simulated in 2026 (private builds): one of 28 kg on casters, and two with two arms, a lift and three
steered wheels. Versions are given where they matter; the rest was seen on 4.0.1.

## The model

- **A wheel as a mesh or a cylinder can scrub.** A caster drawn as a cylinder dragged a robot from 0.8 to 0.1 m/s as it
  swivelled. Use a sphere for a caster: one point of contact.
- **A tyre cylinder rolls onto its outer edge,** so the simulated robot stood about 1.3° longer sideways than on paper.
- **Four rigid wheels on a flat floor are one too many for statics.** The split between diagonals then comes from contact
  stiffness, not physics; only the front-to-back split can be trusted.
- **Wheels with hardly any mass sink into the floor,** and the odometry is wrong for no real reason. In a 7 kg robot with wheels of 1 g the tyres sank 3.6 mm of 50, rolled on a smaller radius, and four quarter turns ended 12.7° off. With the
  wheels' real 0.77 kg and `solref=".004 1"` on tyres and floor it was 0.1°. The sign of it: the error stays the same when you halve the friction.
- **A hard end stop flipped a robot.** Use a soft one: `solref_limit` of `[0.05, 1.0]`.
- **A body with no `<inertial>` takes its mass from its shapes,** a mesh as if it were water. A drawn-only shape there needs
  `mass="0"`.
- **A URDF robot is screwed to the world.** MuJoCo fuses its first link with the ground, so torso and battery are missing from the mass: Upkie weighed 2.545 kg in
  place of 5.339 kg (4.2.0, 2026-12-25). For a robot that moves give the first body a `<freejoint/>` in the MJCF; to weigh a URDF set `spec.compiler.fusestatic = False`.
- **A mocap body has mass too** (409 kg for a 3.2 m table), so add up the robot's own bodies, not the whole model.
- **Contact friction is the larger of the two shapes'** by default.

## Meshes

- **Mesh scale is easy to get wrong.** If the model's default is `scale="0.001"` for files in mm, a mesh in metres needs
  `scale="1 1 1"`, or it shrinks to a point and collides with nothing. That holds for meshes added from Python too.
- **A relative `meshdir` is read from the folder of the file MuJoCo opens.** A scene in another folder that includes the
  robot, or a robot read from text, finds no meshes.
- **`MjSpec.attach` keeps each model's own folder,** so attached robots keep their meshes. A model written into another
  folder needs its `meshdir` restated from there.
- **A hollow part closes up:** nothing falls into a tray, a cup or a gripper, since each collision mesh is wrapped in one convex hull. Split it (CoACD does), and first close
  an open shell, or it comes back as a hundred thin walls. Then test both ways: drawn surface inside the pieces, and
  no piece outside the drawn surface.

## Motors

- **A speed servo that must hold against a slope needs an integral part.** `intvelocity` does it: its state is a target angle
  that moves at the asked speed.
- **Give such an actuator its state** wherever a script places the joint. Left at 0, `pid` with `slewmax` and `intvelocity`
  pull the joint back to 0 at full force; one tipped a robot over.
- **Its state has no limit:** a held wheel winds it up and lurches when freed.
- **Steering three driven wheels twists the base** by 0.7° to 0.9° as they scrub, even around a turn that closes exactly.

## Tipping tests

- **A tip looks like a slide.** The body pivots about its edge and has moved tens of millimetres by the time it leans 10°. Count
  a slide from the moment the table holds still (30 mm), or at any time only while the robot still lies flat (300 mm).

## Sensors

- **A rangefinder leaves out its own site's body,** so put the sensor's housing on that body. It gives a distance, not what
  it hit: `mj_ray` from the site gives both.
- **Many rangefinders are slow.** 360 rays took nine tenths of each step; leave them out when no one reads them.
- **`Renderer.enable_segmentation_rendering()`** tells whether a camera sees a body; `enable_depth_rendering()` gives metres.

## Scenes

- **Attach the room to the robot, not the robot to the room.** `attach` keeps the parent's solver settings and drops the
  child's.
- **Two robots in one picture:** attach one to the other's scene under a name prefix. Delete the second one's keyframe first,
  or it warns. Run each in a process of its own and copy the recorded joints in by name.
- **A plane collides everywhere,** whatever its drawn size.

## Pictures and video

- **Studio pictures** without Blender: [mujoco-showcase-shot](https://github.com/google-deepmind/robotics-antigravity-plugin/tree/d4a1de7/plugins/robotics_simulation/skills/mujoco-showcase-shot),
  a script by Google DeepMind (Apache-2.0), lights a robot softly in MuJoCo's Filament renderer: seven views in 4 s. On Windows make it use
  OpenGL (`GRAPHICS_API_OPENGL`): it asks for Vulkan, which MuJoCo 4.0.1 does not have there, and the process dies without a Python
  error. Before use, check that one source as [these steps](../../wiki-lookup/SKILL.md#before-use) say, with the id
  `robotics-antigravity-plugin`; without the wiki's folder, look at [its commits](https://github.com/google-deepmind/robotics-antigravity-plugin/commits). From a script of your own, call `flags.FLAGS(sys.argv[:1])` first. Its front is +X.
- **The frame must fit the off-screen buffer:** `<visual><global offwidth="1920" offheight="1080"/></visual>`, or `Renderer`
  raises "Image width > framebuffer width".
- **A directional light speckles a wide floor.** A spotlight high above casts clean shadows. The skybox is not lit, so a flat one
  in your page's colour, with fog of the same colour, hides the floor's edge.
- **Turn off `mjVIS_RANGEFINDER`,** or a lidar draws yellow lines everywhere.
- **A camera made with `MjvCamera()` is in perspective** whatever the model says. Set its own `orthographic`; `fovy` is then the
  picture's height in metres.
- **Tell ffmpeg the colours are BT.709** and convert to it, or a browser may shift them.
- **In the viewer, call `set_texts` outside `viewer.lock()`,** or the window hangs; wait a second after `viewer.close()`, or Windows
  can crash at the end.
- **3.14 drew an arrow connector half as long as asked.**

## Upgrades

- **4.0 split the package** into `mujoco`, `mujoco-core` and `mujoco-studio`. Coming from an older one, uninstall it first:
  removing it later deletes files the new ones share, and `import mujoco` fails. The cure is to reinstall all of them together
  with no dependencies.
- **What moved from 3.10 to 4.0.0** on a 60 kg robot: masses and gains nothing; a stopping limit from 1.18 to 1.19 m/s², a fall from
  38° to 37°. From 4.0.0 to 4.0.1: nothing.
- **From 60 joint speeds up, MuJoCo solves sparse** (`mujoco.mj_isSparse(model)`), so a robot in a room may take another path
  through the solver than the robot alone.
- **`python -m mujoco.studio.viewer --gfx=web` serves the whole network with no password.** Stop it after use.
