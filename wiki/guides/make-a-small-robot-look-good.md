---
type: guide
name: Make a small robot look good
summary: What calm, beautiful small robots on wheels have in common, in numbers that you can check in your CAD - height, corners, wheels, colours, one dark zone for the sensors - what makes kits look cheap, how an arm joins the body, and how to split a shell for a printer.
tags: [3d-printed, beginner-friendly]
keywords: [industrial-design, body, shell, proportions, colour, seams, shadow-line, corner-radius, wheel-cover, mobile-robot, mobile-manipulator, hidden-screws, cable-routing, look, aesthetics]
question: How do I make my small robot look calm and well made?
options: [tidybot, innate-mars, hello-robot-stretch, turtlebot, lekiwi]
recommendation: "One closed body in one light, matt colour, one dark belt that holds every sensor, wheels with plain discs, corners of a fifth of the width, no screw to be seen from standing height, and an arm that grows out of the deck without a pedestal."
evidence: researched
last_verified: 2026-12-28
---

# Make a small robot look good

People judge a robot before it moves. A good look costs little when it is planned from the start, and cannot be added at the end. The rules below are **our own reading** of 14 robots on wheels; sizes are the makers', proportions were measured in their pictures and are right to about a tenth.

## Short answer

| Measure | Calm robots | Such as |
|---|---|---|
| Height of the body to its width | 0.3 to 0.8 | [Reachy 2's base](https://docs.pollen-robotics.com/hardware-guide/specifications/mobile-base/) 0.5, [Matic](https://maticrobots.com/product) 0.8 |
| Corners, seen from above | a radius of 20 to 25 % of the width | Matic 26 %, [Kachaka](https://kachaka.life/design/) 21 % |
| Colours | one on half to four fifths of what one sees, one dark one, an accent under 3 % | Kachaka: one grey and a thin silver ring |
| Sensors | **all in one dark zone** in the upper half, 12 to 30 % of the height | Matic, [Starship](https://www.starship.xyz/) |
| Wheels | hidden, or shown on purpose: 0.75 to 0.9 of the body's height, with a plain disc over most of the tyre | Matic 0.77 |
| Gap round a wheel | even, at most 8 % of its diameter | |
| Lines round the body | two at most, and nothing crosses them | |
| Under the body | dark and set back, so that it seems to float | Starship |
| "Eyes" | two round ones at most, 6 to 10 % of the width, or none | |

## What makes a kit look like a kit

1. Plates on posts, with the inside in sight.
2. More than about ten screw heads to be seen from one side.
3. Cable loops longer than one link of the arm.
4. Bought parts on show in their own colours: a green board, a lidar on stilts.
5. Wheels outside the outline, with open hubs.
6. More than three colours, false vents, slogans.
7. Holes everywhere. A grid of holes is honest on a robot for learning, inside one framed field.
8. A box added later that follows no line of the body.

## An arm on top

- **It takes over the outline.** A small arm folded on its deck stands two to three times as high as the body below it. So its folded pose is a thing to design: links level, gripper inside the outline, in the middle.
- **Let it grow out of the body.** [Damien Tanner's TidyBot](https://github.com/dctanner/tidybot/blob/main/hardware/INDUSTRIAL_DESIGN.md) sinks the shoulder into the roof with a gap of 0.45 mm all round: "No pedestal, turntable or neck". A ring round the foot does it too.
- **One dark cable,** held at every link, that disappears in the foot.
- **Links in the colour of the body, joints dark.** A coloured arm makes the accent the largest thing in the picture.

## The shell and the printer

- **A shell of 350 mm fits neither a 220 nor a 256 mm bed.** Two or four pieces, then. Put the seams where a line runs already: at a belt, an edge, over a wheel.
- **Do not hide a seam, draw it.** A small step with an even gap, the shadow line, looks meant and forgives 0.2 mm.
- **Screw each piece to a frame or a plate inside,** and let the joints only line them up. We found no built robot whose split shell holds by its joints alone; some use epoxy.
- **Leave 0.1 to 0.2 mm on each side** for parts that sit still and 0.2 to 0.3 mm for those that slide, and print a test piece first.
- **Large white faces show every fault of the print.** Print them flat on a textured bed, or give them a fine texture.

## What research says, carefully

- **Curves are liked more than corners,** moderately and not by everybody: a review of a hundred years of studies [1]. It is about shapes in general, not about robots.
- **We found no study** that measured trust against the corners or colours of a small robot on wheels.

## Sources

1. [Chuquichambi and others: How universal is preference for visual curvature? (2022)](https://pubmed.ncbi.nlm.nih.gov/36285721/), accessed 2026-12-28
