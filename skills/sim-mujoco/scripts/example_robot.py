"""A small stand-in robot with known numbers, to prove the sim helpers against hand calculation.

Two drive wheels at the rear, two casters in front, a box chassis whose CG is set directly.
A real model is built from the CAD (see the sim-mujoco skill).
"""

import math

# Metres and kilograms.
WHEEL_R, WHEEL_HALF_W, WHEEL_Y, AXLE_X = 0.08, 0.02, 0.15, -0.10
CASTER_R, CASTER_X, CASTER_Y = 0.04, 0.20, 0.12
CHASSIS_MASS, WHEEL_MASS, CASTER_MASS = 8.0, 0.5, 0.1
CG_X, CG_Z = 0.02, 0.14                       # the chassis's own CG
BODY_HALF = (0.20, 0.12, 0.04)                # collision box, bottom 0.05 m above the floor
# Robot shapes meet the world, not each other. Geom groups 3 and up are hidden by default,
# so a drawn shape sits in group 2; a model with separate collision shapes hides those in 3.
ROBOT = 'contype="2" conaffinity="1" group="2"'


def _wheel(side, y):
    return f"""
    <body name="wheel_{side}" pos="{AXLE_X} {y} {WHEEL_R}">
      <inertial pos="0 0 0" mass="{WHEEL_MASS}" diaginertia="1e-3 2e-3 1e-3"/>
      <joint name="wheel_{side}" type="hinge" axis="0 1 0"/>
      <geom type="cylinder" size="{WHEEL_R} {WHEEL_HALF_W}" euler="{math.pi / 2} 0 0" friction="{{mu}}" {ROBOT}/>
    </body>"""


def _caster(side, y):
    return f"""
    <body name="caster_F{side}" pos="{CASTER_X} {y} {CASTER_R}">
      <inertial pos="0 0 0" mass="{CASTER_MASS}" diaginertia="1e-5 1e-5 1e-5"/>
      <joint name="caster_F{side}" type="hinge" axis="0 1 0"/>
      <geom type="sphere" size="{CASTER_R}" friction="{{mu}}" {ROBOT}/>
    </body>"""


def xml(mu=0.8, cg_z=CG_Z):
    """The robot's MJCF; mu is the tyres' and casters' grip, cg_z the chassis CG's height."""
    m = CHASSIS_MASS
    lx, ly, lz = (2 * a for a in BODY_HALF)
    ixx, iyy, izz = m / 12 * (ly ** 2 + lz ** 2), m / 12 * (lx ** 2 + lz ** 2), m / 12 * (lx ** 2 + ly ** 2)
    wheels = _wheel("L", WHEEL_Y) + _wheel("R", -WHEEL_Y) + _caster("L", CASTER_Y) + _caster("R", -CASTER_Y)
    return f"""<mujoco model="example-robot">
<compiler angle="radian"/>
<visual><global offwidth="1920" offheight="1080"/></visual>
<option timestep="0.001" integrator="implicitfast" cone="elliptic" impratio="10"/>
<asset><material name="grid" rgba="0.8 0.8 0.78 1"/></asset>
<worldbody>
  <light pos="1 -1 4" dir="-0.2 0.25 -1" directional="true"/>
  <geom name="floor" type="plane" size="0 0 0.05" material="grid" friction="{mu} 0.005 0.0001" contype="1" conaffinity="1"/>
  <body name="chassis" pos="0 0 0">
    <freejoint name="root"/>
    <inertial pos="{CG_X} 0 {cg_z}" mass="{m}" diaginertia="{ixx} {iyy} {izz}"/>
    <geom name="base" type="box" size="{BODY_HALF[0]} {BODY_HALF[1]} {BODY_HALF[2]}" pos="{CG_X} 0 {0.05 + BODY_HALF[2]}" rgba="0.25 0.45 0.75 1" {ROBOT}/>
{wheels.format(mu=mu)}
  </body>
</worldbody>
</mujoco>
"""
