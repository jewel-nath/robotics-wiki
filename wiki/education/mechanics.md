---
type: stage
name: Mechanics
summary: Forces, gears, screws and fits, drawing in a free 3D program, and printing a part that fits the first or second time, with a test on paper for somebody without a printer.
tags: [beginner-friendly, 3d-printed, freecad]
keywords: [learn, course, beginner, cad, onshape, 3d-printing, design, gears, bearing, tolerance, fit, bracket, lever, torque]
picks: [freecad-first-part, frc-design, game-manual-0]
build: Draw a holder for a small gear motor, test it on paper, then print it and drive a wheel with it
build_with: [software/design/freecad, software/design/slicers, components/motors/dc-gear-motor, lab-tools/3d-printing/fdm-printer]
evidence: researched
last_verified: 2026-12-25
---

# Mechanics

Here you make the parts that nobody sells for your robot. School mathematics is enough. For the calliper and the first screws see
[hand tools](../lab-tools/hand-tools/README.md).

## What to know

- **Torque:** force times distance. A weight held twice as far out pulls the joint twice as hard. [Size a joint](../concepts/size-an-arm-joint.md).
- **Gears:** a ratio of 1:30 turns 30 times slower and nearly 30 times stronger. The rest is lost as heat. [What else a ratio does](../concepts/gears-and-quasi-direct-drive.md).
- **Bearings:** let a bearing carry the wheel, not the shaft of the motor.
- **Stiff by shape:** a rib or a closed box bends far less than a thick flat plate of the same weight.
- **Layers are weak:** a printed part breaks between its layers. Laid on the bed the right way it can be very strong [1].
- **Fits:** two parts of the same size do not go into each other. [Our starting values](../../skills/cad-design-for-printing/SKILL.md#fits) for printed
  parts, until your own test piece says better.
- **Drawing by numbers:** in a good CAD file you change one number and the whole part follows.
- **Screws and inserts:** plan how a part comes off again before you plan how it goes on.

<!-- index:start -->
## Learn it from

- **Start with [New to FreeCAD? Start HERE](https://www.youtube.com/watch?v=KmtqNaGPiiQ)** by Deltahedra. One real part, the stem of a bicycle, from the first sketch to the finished solid in FreeCAD 1.1. Take it when you have never drawn in 3D and want a free program without limits. *Videos; beginner; free; no robot; about 0.9 hours; from 2026.* One video of 56 minutes. It advertises a maker of parts, which you do not need.
- **Then, or instead: [FRC Design Learning Course](https://www.frcdesign.org/learning-course/)** by FRCDesign.org. Onshape and the design of robots together, from a frame over gearboxes to an elevator, by exercises. Take it when you want to design whole mechanisms, not only single parts. *Course; beginner; free; no robot; from 2026.* Made for the school teams of FIRST. Needs an account at Onshape, whose licence for learners is free.
- **Then, or instead: [Game Manual 0](https://gm0.org/en/latest/)** by Teams and helpers of the FIRST Tech Challenge. How small robots drive, lift and grip, with gears, belts, slides and 3D printing, and what goes wrong. Take it when you know what your robot shall do, and look for the mechanism that does it. *Book; beginner; free; no robot; from 2026.* Parts and rules are those of one competition for schools; the mechanics hold for any robot.

[4 more for this stage](courses/README.md#mechanics) in the list of courses.
<!-- index:end -->

## Build this

**First without a printer.** Draw a holder for the yellow TT motor or another [gear motor](../components/motors/dc-gear-motor.md) in
[FreeCAD](../software/design/freecad.md): a plate with the holes of the motor and two holes for the robot's floor. Take the sizes from the motor's data
sheet, or measure one. Print the side with the holes on paper at 100 %, measure a line on the paper to be sure, cut it out and lay it on the motor
or on the sheet's drawing. Wrong holes show at once, and paper costs nothing.

**Then print it.** First a small test piece with holes of several sizes, then the holder. A [slicer](../software/design/slicers.md) makes the file for the
printer. No printer? Look for a library, a school or a makerspace, or cut the same shape out of plywood. Screw the motor in, and drive a wheel.

**A printer is hot and moves by itself.** Stay near for the first layers, and never let it run
[at night or in an empty house](../lab-tools/3d-printing/fdm-printer.md#using-it).

**With an AI agent:** the skill [cad-design-for-printing](../../skills/cad-design-for-printing/SKILL.md) holds wall sizes, holes and traps.

## Ready when

These marks are our own judgement, not a standard:

- The paper fits: every hole lies on its screw.
- The printed holder takes the motor without a file or a hammer, at the second try at the latest.
- You change one number for a longer motor, and nothing in the drawing breaks.
- You lift the robot by its wheel, and the holder neither bends nor cracks.

## Sources

1. [Game Manual 0: 3D printing](https://gm0.org/en/latest/docs/custom-manufacturing/3d-printing.html), accessed 2026-12-25
