# While the robot runs

What to change in `model` and `data` between two steps, to test a robot's software against its simulation: motors that give up, pushes,
slopes, wet floors. From two robots with arms and a lift (private builds, 2026-11 to 2026-12), on MuJoCo 4.0.1.
**Checked** means that [check-run-time.py](../scripts/check-run-time.py) compares it with a hand calculation.

## Motors

| You want | Do | Checked |
|---|---|---|
| A limp motor, as after a power cut | put it in a group of its own, `model.actuator_group[i] = 1`, and switch the group off: `model.opt.disableactuator = 1 << 1`. No new compile. Set it back to 0 and the motor works again | yes: no force at all |
| A motor that only brakes | set a position servo's control to its own length between `mj_step1` and `mj_step2`. Set before `mj_step`, the length is one step old and leaves a force | yes |
| To hold a joint where it stands | leave its setpoint alone. A loaded servo stands below its setpoint by load / `kp`; give it its own place as the new setpoint and it drops as much again | yes |
| To stop a speed servo that adds up (`intvelocity`) | set its control to 0 **and** its state to the point where it gives no force. One that was held while it wound up pushes on after the stop | |
| To place a joint by script | set the actuator's state too ([traps](traps.md#motors)) | |

- **From 4.0, controls and motors are counted apart:** `nu` is the controls, `nactuator` the motors, and a motor can have two controls.
  Reach a motor's control through `actuator_ctrladr`.
- **Mind the gear:** a position servo works on `actuator_length`, the joint's angle times its gear. Given the joint's own angle, a 2:1
  servo pulls the joint to half of it.

## The world

| You want | Do | Checked |
|---|---|---|
| To push the robot | `data.xfrc_applied[body] = (fx, fy, fz, tx, ty, tz)`, at the body's centre of mass, in the world's frame. It stays until you change it; `mj_resetData` clears it | yes |
| A slope | turn gravity instead of the floor: `model.opt.gravity = g·sin(a), 0, −g·cos(a)`. The robot tips at the same angle, and no scene has to change | yes |
| A slippery patch | give the tyres `priority="1"`, then change `model.geom_friction[tyre, 0]`. With equal priority the larger grip of the two counts, and a tyre of 0.01 stands on a normal floor as if nothing had happened | yes |
| One more thing in the scene | attach an `MjSpec` of it under a name prefix, before the compile | |

## Reading it

- **`mj_kinematics` does not move the cameras** (checked). Call `mj_comPos` and `mj_camlight` as well, or each camera reads its last place.
- **Read the step's motor forces first.** `mj_forward` works `actuator_force` out again for the state after the step.
- **A robot that explodes starts again by itself,** at rest with every control at 0, and nothing on the screen says so. After each run,
  check that no entry of `data.warning` has a count.

## Many runs

- **`mujoco.batch`** steps many copies of one model on all cores, to the last bit like a plain loop. Grip, gravity and motor limits can
  differ from copy to copy. 41 floor tests took 16 s.
- **Memory is the limit, not the processor.** One process with a detailed robot took 1 to 2.5 GB at its peak, most of it while compiling
  the meshes. Twelve at once ran slower than four.

## Joints and shapes

- **A coupling between light parts is soft.** A gripper finger of 10 g, tied to its twin by an equality, was pushed 9° past its stop by the
  grip, because MuJoCo scales the stiffness by the inertia it moves. `solref="0.005 1"` with `solimp="0.999 0.9999 0.001"` held it within 0.6°.
- **Pieces from CoACD come out swollen,** a closed box by 4 % of its volume. Rebuild each piece from the part's own surface points in its
  region, taken every 0.5 mm: corners alone left one wall 44 mm out.
- **A hull's thin faces can point the wrong way.** Hull corners are stored in single precision, so read a face's plane only when it leaves
  no corner of the hull outside.

## A URDF in MuJoCo

- `effort` becomes the joint's force limit, and 0 means none. `velocity` is ignored.
- `<mimic>` becomes a joint equality, soft like the one above.
- Fixed links are merged and visual shapes dropped, unless the file says otherwise in its `<mujoco>` block:
  `<compiler fusestatic="false" discardvisual="false"/>`. The way there and back:
  [ros2-robot-description](../../ros2-robot-description/references/simulators.md#mujoco).
- To compare a URDF with the model it came from, put both in 100 random poses and compare each link's place.
