---
type: playbook
name: Deployment
summary: How to turn a robot that works for its builder into one that works every day for others - start at boot, low battery, charging, updates with a way back, access, a one-page instruction - and what comes before several robots or a sale.
tags: [deployment, safety, ros2, docker]
keywords: [playbook, checklist, daily-use, systemd, update, rollback, maintenance, handover, manual, fleet, sale]
done: Somebody else starts, stops, charges and uses it for a week with one page of instructions, and an update was made and taken back
evidence: researched
last_verified: 2026-12-25
---

# Deployment

**Stage 11 of 12.** A tested robot goes in. One comes out that works on a Tuesday without you.

**In your hand at the end:** a robot that starts by itself, a numbered release that you can go back to, and one page of instructions.

**Who can do it:** you, for your own rooms. For other people's rooms ask somebody who knows safety; for a sale, a lawyer or a test house too.

## Before you start

- The gate of [stage 9](testing.md) is passed, with nothing open that could hurt somebody.
- Somebody who did not build it, and who will use it for a week.

## Checklist

1. [ ] **Let it start at power-on:** programs run, motors stay off until a person starts them. Five cold starts out of five. [Start as a service](../skills/ops-bringup/references/systemd.md).
2. [ ] **Decide what happens at a low battery:** it says so, stops in a free place, and shuts its computer down before the pack cuts off. [Why](../wiki/components/power/battery.md#traps).
3. [ ] **Make charging a routine:** the right charger, a place that does not burn, somebody in the room, never overnight. [The rules](../wiki/components/power/battery.md#the-rules-that-prevent-a-fire).
4. [ ] **Give the software a number, and practise the way back:** install a new release, then return to the old one. [Choose a way to deploy](../wiki/guides/choose-a-deployment-method.md).

   *With an AI agent:* it builds and tests the release. A person installs it, with the robot in sight and its wheels in the air for the first start.
5. [ ] **Close the doors:** own passwords, no port open to the internet, a list of who may command it. [Access from outside](../skills/ops-fleet/references/remote-access.md), [a browser as remote control](../skills/ros2-web-bridge/SKILL.md).
6. [ ] **Keep the logs small and useful,** and store no picture or sound that the job does not need. Tell the people in the room that it has a camera: [what it may record in a home](../wiki/guides/what-a-robot-may-record-in-a-home.md). [Logs](../skills/ops-bringup/references/logs.md).
7. [ ] **Write the page for its user:** what it is for, how to stop it, how to start and charge it, where it must not go, whom to call. The stop comes first.
8. [ ] **Write the list for its keeper.** Weekly: press the red button while it moves. Monthly: hair in caster and wheels, screws, plugs, wear of the pack.
9. [ ] **Hand it over for a week,** and say nothing. Each question that comes belongs into the page.
10. [ ] **Several robots?** Give each a name, its own settings and a group that gets the update first. [A fleet](../skills/ops-fleet/SKILL.md).
11. [ ] **To be sold or given away?** Stop here, and go through [what a robot must meet](../wiki/guides/what-a-robot-must-meet-before-it-is-sold.md) from the top: risk assessment, technical file, declaration, mark. It is no legal advice.

**A lithium battery that smells, hisses, smokes or swells:** do not touch or carry it. Leave the room and [call the fire service](../wiki/lab-tools/safety/lipo-bag-extinguisher.md#using-it). This sentence belongs on the user's page.

## Gate

Our own judgement, not a standard:

- A week of use by somebody else, without a call to you that the page could have answered.
- The way back to the old release took minutes, and the robot drove afterwards.
- The user stopped it at once when you asked, without looking for the button.

A passed gate is no certificate, and it does not make the robot safe for strangers.

## The example robot

- **One robot, one flat:** ROS 2 from its packages, one service, no container.
- **After switching on** the Pi starts in the program "ready", and the wheels stay dead until somebody presses the start button of the relay.
- **Low battery:** the robot reports it at 10.5 V, 3.5 V a cell, stops there and shuts down (assumed; the protection inside the pack cuts off by itself, later). The driver board measures behind the relay: with the red button pressed its reading falls to 0 V, and that is no empty battery.
- **On its page:** no stairs without a closed door, no children alone with it, charge it out of the body and only while somebody is in the room.

## What goes wrong most

- [It works by hand, but not at start-up](../wiki/guides/find-a-fault.md#it-works-in-my-terminal-but-not-as-a-service-at-start-up)
- [A device has another name after a restart](../wiki/guides/find-a-fault.md#after-a-restart-the-left-arm-is-the-right-one-or-a-device-has-another-name)
- [It goes dark when it brakes](../wiki/guides/find-a-fault.md#the-whole-robot-goes-dark-when-it-brakes-or-drives-downhill)
- [Nothing happens when it is switched on](../wiki/guides/find-a-fault.md#the-robot-does-not-start-nothing-happens-when-i-switch-it-on)

## If you go back

A new user, a new room or a new load is a new requirement: [stage 1](requirements.md), then [stage 9](testing.md) again. The same fault twice in the week: the stage that its table in [Testing](testing.md#if-you-go-back) names.

Next: [Showing it](showing.md).
