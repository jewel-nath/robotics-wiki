---
type: playbook
name: Electronics
summary: How to wire a small robot on the table - buy or make the board, a table of pins, a drawing, crimped cables, fuse, converter and red button - and prove it with a multimeter before a battery comes near it.
tags: [power-design, safety, kicad]
keywords: [playbook, checklist, electronics, wiring, circuit-board, pcb, fuse, converter, emergency-stop, relay, multimeter, crimping, bom]
done: Everything is wired on the table, the red button is tested, and the meter finds no short and no swapped wire
evidence: researched
last_verified: 2026-12-25
---

# Electronics

**Stage 4 of 12.** The drawing goes in. A wired and measured robot comes out, laid out on the table, and no battery has touched it.

**In your hand at the end:** a table of pins, a wiring drawing that matches the wires, and a page of measurements.

**Who can do it:** you, with a ready pack that has its protection inside. First cables and solder joints: with somebody who has done it. **Do not build a pack from cells
alone,** and leave everything on mains voltage to an electrician.

## Before you start

- The gate of [stage 2](architecture.md) is passed, and the parts are here.
- The tools of [a first soldering bench](../wiki/lab-tools/sets/first-soldering-bench/README.md), a crimping tool and a [bench supply with a current limit](../wiki/lab-tools/measuring/dc-power-supply.md). Never soldered? First [Electronics](../wiki/education/electronics.md) in Education.
- **The battery stays in its box** until stage 8.

## Checklist

1. [ ] **Read the maker's page of each board** and note its largest voltage and current, its plugs, and what it does when only USB feeds it. A board of your own goes through [its steps](../wiki/build-with-ai/pcb-design/steps.md) and [the freeze gate](../skills/pcb-freeze-gate/SKILL.md) before anybody orders it.
2. [ ] **Write the table of pins:** each signal, its pin, its voltage. Each pin has one job, and the maker's page says that it can do it. [Pins of the classic ESP32](../wiki/components/microcontrollers/espressif-esp32.md#using-it).

   *With an AI agent:* give it the maker's page and the table. It names the line for each pin. A pin from memory does not count.
3. [ ] **Draw the wiring** with colour, thickness, plug and fuse of each wire. [Which tool draws it](../skills/diagram-figures/SKILL.md).
4. [ ] **Make the cables.** Crimp what moves, and pull at each joint: it holds. Plus and minus cannot be plugged the wrong way round. [Plugs and wire](../wiki/components/power/power-connector.md).
5. [ ] **Put the main fuse right at the battery's plus,** before anything else, in a holder with a cap. [Fuses](../wiki/components/power/fuse.md).
6. [ ] **Test the converter alone** on the bench supply: 5.0 to 5.2 V, without the computer. Mark its plus. [Voltage converters](../wiki/components/power/voltage-converter.md#using-it).
7. [ ] **Test the red button alone,** with the bench supply at the battery's voltage and 0.5 A, and no motor board connected. The door of the relay's test button is open. The relay closes at the start button, opens at the red one, and stays open when you let it out. [Emergency stop parts](../wiki/components/power/emergency-stop.md#using-it).
8. [ ] **Connect everything on the table, without battery and supply, and measure:** no beep from plus to minus, and at each plug plus is plus. [Before the first power-on](../wiki/guides/size-the-power-and-the-emergency-stop.md#before-the-first-power-on).

   *With an AI agent:* it compares your photo and your measurements with the drawing. It cannot see a loose wire, and it does not say "it is safe to switch on".
9. [ ] **Prepare the place to charge:** the charger for this kind and number of cells, a surface that does not burn, away from your way out. [The rules that prevent a fire](../wiki/components/power/battery.md#the-rules-that-prevent-a-fire).
10. [ ] **Bring the list of parts up to date** with what you really used.

**A lithium battery that smells, hisses, smokes or swells:** do not touch or carry it. Leave the room and [call the fire service](../wiki/lab-tools/safety/lipo-bag-extinguisher.md#using-it).

## Gate

- Drawing and wires agree. Somebody else checked them with a finger on each wire.
- The meter shows no connection between plus and minus, at the battery's plug and behind the converter.
- The red button opened the relay ten times out of ten, and letting it out closed it never (the count is our own judgement).
- For a board of your own: each step of its freeze gate is green.

## The example robot

```text
battery +
  |
fuse 7.5 A
  |
  +-- converter 5 V --> Raspberry Pi --> USB: lidar, driver board
  |
  +-- contact 1 of the relay --> driver board --> 2 motors
  |
  +-- red button --+-- start button -------------+-- coil --> battery -
                   +-- contact 2 of the relay ---+
```

- **How it holds itself:** the start button feeds the coil, and contact 2 keeps feeding it. The red button breaks both, so letting it out changes nothing. A diode lies across the coil, its band towards plus. [The four parts](../wiki/components/power/emergency-stop.md#which-one).
- **Leave the relay's little door open.** Shut, it holds the relay's test button down, and then the motors stay on whatever the red button does. [More](../wiki/components/power/emergency-stop.md#traps).
- **The relay closes from 9.6 V,** so the start button does nothing on an empty battery. The robot stops itself at 10.5 V, well before.
- **Stop the programs before you press start.** It gives the motors power again, and if a program went on sending a speed, the robot [races off](../wiki/software/navigation/linorobot2.md#traps), faster than it was told.
- **What stays on:** the Pi, the lidar, and the driver board, which gets 5 V from the Pi's USB. Its motors have no power then: [USB does not reach them](../wiki/components/microcontrollers/espressif-esp32.md#the-general-driver-for-robots). **What rolls on:** the robot, up to 0.3 m on a hard floor (computed with 1.5 % rolling resistance, as in the [guide](../wiki/guides/size-the-power-and-the-emergency-stop.md#9-what-moves-after-the-stop)), and further down a ramp. Its gears may hold it sooner.
- **What the driver board can do:** its motor chip bears 1.2 A for each motor, and a blocked one asks for 1.1 A, so never hold a wheel for long. It reads the battery's voltage for stage 11, but only while the relay is closed.
- **Not in the wiki, so read it at the maker's page:** the plug of the battery.

## What goes wrong most

- [The fuse blows again and again](../wiki/guides/find-a-fault.md#the-fuse-blows-again-and-again): never put in a bigger one.
- [A wire or plug gets hot](../wiki/guides/find-a-fault.md#a-wire-plug-or-fuse-holder-gets-hot-or-turns-brown)
- [Nothing happens when it is switched on](../wiki/guides/find-a-fault.md#the-robot-does-not-start-nothing-happens-when-i-switch-it-on)
- [Your own board does not work](../wiki/guides/find-a-fault.md#my-own-circuit-board-does-not-work)

## If you go back

A part does not bear the voltage, or the fuse is too small for the peak: back to the sums of [stage 2](architecture.md). No room for plug or button: [stage 3](mechanics.md).

Next: [Firmware](firmware.md).
