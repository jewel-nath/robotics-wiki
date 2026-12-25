---
type: playbook
name: Idea and requirements
summary: How to turn an idea for a robot into one page of numbers that can be tested, with what already exists, the budget, what it must never do, and what stays out.
tags: [beginner-friendly, safety]
keywords: [playbook, checklist, requirements, idea, specification, budget, scope, build-or-buy, first-robot, project-start]
done: One page says in numbers what the robot does, what it costs and what it does not do, and somebody else understood it
evidence: researched
last_verified: 2026-12-25
---

# Idea and requirements

**Stage 1 of 12.** An idea goes in. One page of numbers comes out, and every later stage tests itself against it.

**In your hand at the end:** a filled `PROJECT.md` with the job, the numbers, the budget and the decision to build, buy or copy.

**Who can do it:** you alone, in an evening or two. Ask one person who would use the robot.

## Before you start

Nothing has to be there. New to robots? [Education](../wiki/education/README.md) says what to learn first, and you can learn it on the way. Make a folder with
Git in it from the [project template](../templates/project/PROJECT.md); with an AI agent, [/new-project](../.claude/commands/new-project.md) does it.
No Git yet? For this stage a sheet of paper will do.

## Checklist

1. [ ] **Write the job in one sentence.** Who gets what done, where? It is right when a stranger can say when the job is finished. Ideas and gaps: [Applications](../wiki/applications/README.md).
2. [ ] **Look for a robot that does it already.** Note three, each with its price and the reason why it is not enough. No reason? Then buy or copy it. [All robots](../wiki/robots/README.md).

   *With an AI agent:* let it compare from the wiki's pages. It names page and date for each figure, and leaves empty what is not there.
3. [ ] **Choose one robot to learn from,** and see whether its licence allows what you plan. [Choose a licence](../wiki/guides/choose-a-licence-for-an-open-robot.md).
4. [ ] **Turn each wish into a number with a unit:** load, speed, running time, size, floor, steepest ramp, highest sill, narrowest door. Measure your doors and sills today.

   *With an AI agent:* let it ask for what is missing. "Fast" and "light" do not pass. It may not fill in a number for you without the word "assumed".
5. [ ] **Write what it must never do, and who may come near:** children, pets, stairs, a hand in the arm. For each, how it stops. [What a risk assessment asks](../skills/arch-safety/references/standards.md#risk-assessment-what-the-builder-brings).
6. [ ] **Will it ever be sold or given to others?** Then list the laws now, because they change the design. [What a robot must meet](../wiki/guides/what-a-robot-must-meet-before-it-is-sold.md). That page is no legal advice.
7. [ ] **Add up the money:** parts, tools that you lack, post and tax, and a fifth on top for what breaks. [Sets of tools with their price](../wiki/lab-tools/README.md).
8. [ ] **Strike out at least three wishes** and write them under "not in the first version".

## Gate

Our own judgement, not a standard:

- Each requirement has a number, a unit and a way to test it.
- Somebody else read the page and told you the job back correctly.
- The budget is not below the parts of the robot that you learn from, or you can say why.
- The decision to build stands in `docs/decisions.md` with its reason and date.

## The example robot

It runs through all twelve stages. **Nobody has built it:** its numbers are computed or assumed, to show how the stages hang together.

| It must | Number | Tested in |
|---|---|---|
| bring a letter or a small parcel from the desk to the door | 200 g; 1.2 kg for the whole robot with it | stages 3 and 9 |
| drive on hard floors | ramps up to 3°, sills up to 5 mm, no carpet | stage 9 |
| drive slowly | 0.3 m/s | stage 9 |
| stop when its computer or the network fails | within half a second, so about 0.15 m plus the braking | stages 5, 8 and 9 |
| run | 45 minutes | stage 9 |
| fit through chair legs, and onto the bed of a common printer | round, 200 mm across | stage 3 |
| cost | at most $500 in parts, without tools | stage 2 |

**Not in the first version:** carpet, stairs, outdoors, an arm, a dock to charge, other people's homes. **Learned from:** [TurtleBot3](../wiki/robots/turtlebot3.md) for size and
battery, the [Waveshare UGV Rover](../wiki/robots/waveshare-ugv-rover.md) for its board.

## What goes wrong most

- The computer is bought before anybody knows what runs on it: [traps of choosing a computer](../wiki/guides/choose-a-robot-computer.md#traps).
- A design is copied whose licence forbids it: [no licence means no permission](../wiki/guides/choose-a-licence-for-an-open-robot.md#short-answer).
- "It is only a kit" or "it is not a toy", and the law sees it otherwise: [kits, open files and changed robots](../wiki/guides/what-a-robot-must-meet-before-it-is-sold.md#kits-open-files-and-changed-robots).

## If you go back

This is the first stage, and most others send you here once. Change the number here first, then repeat the gate of each stage that uses it: **mass** in 2, 3 and 7,
**speed** in 2, 7 and 9, **running time** in 2 and 9.

Next: [Architecture](architecture.md).
