---
type: stage
name: Electronics
summary: Voltage, current, a microcontroller, a first sensor and a first motor, learned in a free simulator before you buy a board, with what must never be done with batteries and wall sockets.
tags: [beginner-friendly, esp32, arduino, safety]
keywords: [learn, course, beginner, circuit, soldering, breadboard, ohms-law, pwm, sensor, servo, h-bridge, wokwi, simulator, microcontroller]
picks: [mcwhorter-arduino, wokwi, adafruit-soldering]
build: A servo that turns away when a hand comes near, first in the browser and then on the table
build_with: [components/microcontrollers/espressif-esp32, components/sensors/distance-sensor, components/motors/pwm-servo, lab-tools/sets/first-soldering-bench]
evidence: researched
last_verified: 2026-12-25
---

# Electronics

Here a program touches the world for the first time: it reads a sensor and moves a motor. You need no knowledge before this stage. A few lines
of Python from [Computer](computer.md) help.

**Safety first.** Take power from a USB port, AA cells or a finished power supply, and never open anything that is plugged into the wall. Begin without
lithium cells: read [the rules that prevent a fire](../components/power/battery.md#the-rules-that-prevent-a-fire) before you use the first one.

## What to know

- **Voltage, current, resistance:** voltage pushes, current flows, resistance holds it back. Volts divided by ohms gives amperes.
- **Ground:** all parts share one common line back. A missing ground is the first thing to look for when nothing works. [What to check then](../guides/find-a-fault.md).
- **3.3 V and 5 V:** the pins of an ESP32 are made for 3.3 V. A sensor that answers with 5 V needs two resistors between.
- **Input and output:** a pin reads a button or a sensor, or it switches something small, such as an LED.
- **PWM:** switched on and off very fast, a pin dims a light, tells a servo its angle, or sets the speed of a motor.
- **A pin never feeds a motor.** A motor takes far more current than a pin gives. It gets its own supply and a
  [driver](../components/motor-drivers/dc-motor-driver.md).
- **Buses:** I2C, SPI and serial carry many values over a few wires. [How fast one is](../concepts/how-fast-a-bus-is.md) depends mostly on waiting.
- **Wire and fuse** belong together, and the fuse protects the wire: [work both out](../concepts/wire-voltage-drop-and-fuse.md) before you connect a battery.
- **Measure before you guess:** a [multimeter](../lab-tools/measuring/multimeter.md) finds the broken wire in a minute.

<!-- index:start -->
## Learn it from

- **Start with [Arduino Tutorials](https://toptechboy.com/arduino-lessons/)** by Paul McWhorter, toptechboy.com. 68 lessons from the first LED over Ohm's law and sensors to servos and DC motors, with homework. Take it when you have never touched a wire and want somebody to show you each step. *Videos; beginner; free; no robot; from 2019.* Made for an Arduino Uno R3 and a kit of parts. Much of it can be followed in the simulator Wokwi. Take the list called NEW.
- **Then, or instead: [Wokwi](https://docs.wokwi.com/)** by Wokwi. Wire and program an ESP32 or Arduino with sensors, servos and displays in the browser, from ready examples. Take it when you have no parts yet, or want to know whether the fault is in the program or in the wires. *Interactive; beginner; free; no robot; from 2026.* Free for personal use. Projects of the free plan are public. It has servos and stepper motors, but no DC motor.
- **Then, or instead: [Adafruit Guide To Excellent Soldering](https://learn.adafruit.com/adafruit-guide-excellent-soldering)** by Bill Earl, Adafruit. Good and bad solder joints in pictures, the tools, and how to repair a mistake. Take it when you solder for the first time, or your joints break. *Tutorial; beginner; free; no robot; from 2024.*

[10 more for this stage](courses/README.md#electronics) in the list of courses.
<!-- index:end -->

## Build this

**First in the browser, for nothing.** Open an [ESP32 in Wokwi](https://wokwi.com/projects/new/esp32) and add a distance sensor HC-SR04 and a servo: the
simulator has both [1]. Print the distance. Then let the servo turn away when something is nearer than 15 cm.

**Then on the table.** The same with an [ESP32 board](../components/microcontrollers/espressif-esp32.md), a
[distance sensor](../components/sensors/distance-sensor.md) whose signal is made for 3.3 V, and a [small servo](../components/motors/pwm-servo.md) with
its own 5 V. After that replace the servo by a [gear motor](../components/motors/dc-gear-motor.md) with a driver. That is one wheel of your robot.

**Then two things at once.** While your program waits for the sensor, nobody holds the speed of the motor. An [RTOS](courses/README.md#introduction-to-rtos) lets one board do both.

**Then solder it.** The [first soldering bench](../lab-tools/sets/first-soldering-bench/README.md) has the tools. The tip burns skin at once and the smoke
harms the lungs: glasses on, [the smoke away from your face](../lab-tools/soldering/fume-extractor.md), and wash your hands afterwards.

## Ready when

These marks are our own judgement, not a standard:

- The servo turns away from your hand ten times out of ten, and stays still when nobody is there.
- You can say how much current flows through an LED with its resistor, and your multimeter agrees within a tenth.
- Somebody pulls out one wire while you look away, and you find it within five minutes.
- The motor changes speed and direction, and the board does not restart when it does.

## Sources

1. [Wokwi: supported hardware](https://docs.wokwi.com/getting-started/supported-hardware), accessed 2026-12-25
