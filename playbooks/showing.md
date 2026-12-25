---
type: playbook
name: Showing it
summary: How to show a robot honestly - a front page that says what it does and what not, numbers with their kind, files that a stranger can rebuild, pictures, a film of the real machine - and how to keep private things out.
tags: [visualization, freecad]
keywords: [playbook, checklist, documentation, readme, film, video, render, licence, open-source, publishing, build-guide, exploded-view]
done: A stranger understands it in a minute, starts from the files without asking, and finds every number marked as measured, computed or claimed
evidence: researched
last_verified: 2026-12-25
---

# Showing it

**Stage 12 of 12.** A robot and its folder go in. A page, pictures and a film come out that others can trust and use.

**In your hand at the end:** a front page, a set of files with a licence, five pictures and a film of a minute.

**Who can do it:** you and an AI agent. You alone decide what goes online.

## Before you start

- Something real: after [stage 8](bringup.md) at the earliest. For a simulated robot, say "simulated" in the first line.
- The table of [stage 9](testing.md), as far as it goes.

## Checklist

1. [ ] **Write the front page:** a picture, what it does in one sentence, what it does not do, what it costs, how to start. Begin from [this file](../templates/project/README.md).
2. [ ] **Mark each number:** measured, computed, the maker's or assumed, with its date. [How this wiki lists a robot](../templates/robot.md) shows what builders ask for.
3. [ ] **Choose the licences:** one for hardware, one for software, one for texts. Keep the notices of what you took from others. [Choose a licence](../wiki/guides/choose-a-licence-for-an-open-robot.md).
4. [ ] **Put the files in order:** CAD and STEP, print files with their direction, wiring, firmware, software, list of parts with the day of each price. [Drawings of the parts](../skills/cad-drawings-and-checks/SKILL.md).
5. [ ] **Take private things out:** passwords and keys, also from the history of Git, addresses, faces, and the map of your flat. [Secrets](../skills/ops-docker-ci/SKILL.md#8-keep-secrets-out).

   *With an AI agent:* let it search for them and list what it finds. It does not publish.
6. [ ] **Draw how it works:** a block diagram, the wiring, the body taken apart. [Figures](../skills/diagram-figures/SKILL.md).
7. [ ] **Make the pictures:** photos of the real one in daylight, before a plain wall; a picture from the CAD is called a render. [Blender](../skills/video-blender/SKILL.md).
8. [ ] **Film the real robot** doing its job from beginning to end without a cut. Write into the picture: real speed or how much faster, and by itself or steered by hand. Show a failure too.
9. [ ] **Let a stranger start from a fresh copy,** and watch without helping. Mend each place where the stranger stops.
10. [ ] **Give back what helps others:** a trap, a measured number, a part that is not as its maker says. [/promote](../.claude/commands/promote.md) brings it into this wiki.

## Gate

- The stranger said after a minute what the robot does and what it does not do.
- A fresh copy builds, and the list of parts matches the real robot.
- No number without its kind, no film that hides a hand, a cut or a higher speed.
- Each folder has a licence, and the search for private things found nothing in the last version and in the history.

## The example robot

It is itself a case for this stage. The honest front page would say: "**Designed on paper. Nobody has built it.** The sums come from the calculators of this wiki, the prices from makers' shops on the day beside them,
and the mass is assumed." Without a photo, because there is none.

## What goes wrong most

- A tool or part was taken without its notice: [what other licences ask](../wiki/guides/choose-a-licence-for-an-open-robot.md#options-compared).
- The 3D model is too heavy for a web page, or colours are wrong in the film: [traps of Blender](../skills/video-blender/SKILL.md#traps).
- The diagram shows last month's robot: [traps of figures](../skills/diagram-figures/SKILL.md#traps).

## If you go back

A question that the page cannot answer mostly means that a number is missing: measure it in [stage 9](testing.md). A better idea for the next version starts at [stage 1](requirements.md).
