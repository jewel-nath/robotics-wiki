---
type: playbook
name: Mechanics
summary: How to get from parts on the table to a printed body in which everything fits, that stands safely and weighs what was planned, with test pieces before the long prints.
tags: [3d-printed, freecad, beginner-friendly]
keywords: [playbook, checklist, mechanics, cad, chassis, body, 3d-printing, tolerance, heat-set-insert, centre-of-mass, assembly]
done: The printed body holds every part, stands on all its feet, does not tip, and the scale shows no more than planned
evidence: researched
last_verified: 2026-12-25
---

# Mechanics

**Stage 3 of 12.** Parts and their sizes go in. A body comes out that holds them all, without electricity yet.

**In your hand at the end:** the assembled body with every part in its place, its weight on the scale, and the CAD files.

**Who can do it:** you alone, with a [3D printer](../wiki/lab-tools/3d-printing/fdm-printer.md) or a printing service. Never drew a part? First the stage [Mechanics](../wiki/education/mechanics.md) of Education.

## Before you start

- The gate of [stage 2](architecture.md) is passed, and the real parts lie on the table. A maker's drawing is second best.
- A caliper, a kitchen scale and a CAD program, such as [FreeCAD](../wiki/software/design/freecad.md).

## Checklist

1. [ ] **Measure every part with the caliper:** body, holes, shaft, plug and the room for its cable. Each size is a number in one list. For many bought parts the [maker's CAD file](../wiki/components/cad/README.md) gives the holes, to compare with yours. [Seven steps with AI](../wiki/build-with-ai/3d-cad/steps.md).
2. [ ] **Put all sizes into one file** and draw from it, so that a change is made once. [CAD as scripts](../skills/cad-freecad-parametric/SKILL.md).

   *With an AI agent:* it writes and builds the script. It may not type a size twice, and may not change a limit so that a check passes.
3. [ ] **Place boxes before you draw walls:** wheels, feet, battery low and between them, the lidar where it sees all round. Get mass and centre of mass. [Design checks](../skills/cad-design-checks/SKILL.md).
4. [ ] **Compute where it tips,** with load and at its worst. The margin is 2 or more. [Tipping and braking](../wiki/concepts/tipping-and-braking.md).
5. [ ] **Draw the parts for the printer:** walls in whole lines, load along the layers, metal where a screw is tightened. [Design for printing](../skills/cad-design-for-printing/SKILL.md).
6. [ ] **Check the assembly:** nothing overlaps, each part touches what holds it, a screwdriver reaches each screw, the battery comes out alone, a hand finds the red button. The same [checks](../skills/cad-design-checks/SKILL.md).
7. [ ] **Print the test pieces first:** a pocket for the motor, a hole with an insert, a slide. Put your own clearances into the file. [Which pieces](../skills/cad-design-for-printing/SKILL.md#checks).
8. [ ] **Print the parts.** Settings and files: [slicers](../wiki/software/design/slicers.md). Air the room.
9. [ ] **Put it together without electricity.** All feet touch the floor, it rolls straight when pushed, and nothing rattles when you shake it.
10. [ ] **Weigh it** with everything and the load, and find the centre of mass: balance it across a round stick, and mark the line. Compute step 4 again with both.

## Gate

- The scale shows no more than the mass of stage 1.
- The tipping margin is 2 or more, with the measured centre of mass.
- The battery is out in under a minute, without taking anything else apart (our own judgement).
- A second set of parts could be printed from the files without asking you.

## The example robot

- **Shape:** a round plate of 200 mm, wheels 160 mm apart, the ball caster behind. The battery lies on the plate between axle and caster, the lidar stands on top, the tray for the letter hangs below it.
- **Mass, assumed until it is weighed:** battery 106 g, lidar 110 g and caster 30 g by their makers; print 400 g; the rest 350 g; load 200 g. Together just under 1.2 kg.
- **Tipping:** the centre of mass 80 mm high and 30 mm behind the axle (assumed), with a hard stop at 1 m/s² down the ramp: `python tools/calc/tipping.py --height 80 --edge 30 --speed 0.3 --braking 1 --slope 3`
  gives **margin 3.16 ×** and **tips at slope 20.6 °**. If the battery slides forward to the axle, nothing is left, so the pocket holds it there.
- **The sill:** a caster should be [three times as high](../wiki/guides/choose-a-base-and-its-motors.md#casters) as the step that it crosses. The ball has 19 mm, so 5 mm it is.

## What goes wrong most

- [A printed part breaks or gets soft](../wiki/guides/find-a-fault.md#a-printed-part-breaks-bends-or-gets-soft)
- [Screws come loose](../wiki/guides/find-a-fault.md#screws-come-loose-and-the-robot-rattles)
- [It tips when it brakes](../wiki/guides/find-a-fault.md#the-robot-tips-over-when-it-brakes-turns-or-reaches-out)
- [Wi-Fi is weak in the case](../wiki/guides/find-a-fault.md#wi-fi-is-good-on-the-desk-and-bad-in-the-robot): metal or the battery lies in front of the antenna.

## If you go back

Too heavy: compute the motors of [stage 2](architecture.md) again with the weighed mass. It tips: lower the battery here first; if that is not enough, the size in [stage 1](requirements.md) is wrong.

Next: [Electronics](electronics.md), if it did not run beside this one.
