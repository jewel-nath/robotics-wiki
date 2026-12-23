---
type: part
name: ZLTECH ZLAC8015D
summary: One box that drives two hub motors from 24 to 48 V over CANopen or RS485, 15 A each and 30 A for a moment, with an emergency-stop input and outputs for two parking brakes; made for ZLTECH's own wheels.
tags: [zltech, zhongling, zlac8015d, zlac8030l, hub-motor, servo-driver, dual-channel, canopen, cia402, modbus, rs485, agv, amr]
category: driver
subcategory: bldc-driver
maker: ZLTECH (Shenzhen ZhongLing)
model: ZLAC8015D
specs: {supply_v: "24-48", current_a: "15 typical, 30 peak", channels: 2, bus: "CANopen (CiA 301, 402) or RS485 Modbus RTU", inputs: 2, brake_outputs: 2}
interfaces: [can, rs485]
cost: {usd: , qty: 1, as_of: 2026-12-23, source: }
where_to_buy: []
datasheet: "https://github.com/openAMRobot/openamr-platform-hw/tree/main/datasheets/ZLTech/drivers/ZLAC8015D_Manuals"
alternatives: [odrive-s1]
evidence: researched
last_verified: 2026-12-23
---

# ZLTECH ZLAC8015D

The driver that belongs to [ZLTECH's hub motors](../actuators/zltech-zllg65.md): two wheels, one box, one cable to the computer.
[OpenAMRobot](../../robots/openamrobot.md) plans it for its new base. It saves you the tuning that an ODrive asks for.

## Specs

| Spec | Value | Source |
|---|---|---|
| Supply | 24 to 48 V; stops above 75 V and below 16 V | [1] |
| Current | 15 A typical, 30 A peak | [1] |
| Bus | CANopen, or RS485 with Modbus RTU at 115,200 baud from the factory | [1][2] |
| Modes | position, speed and torque; profile modes after CiA 402 | [2] |
| Inputs | two isolated ones: enable, start and stop, **emergency stop** or limit; pulses longer than 10 ms, a resistor for 12 or 24 V | [1] |
| Protection | over- and undervoltage, overcurrent, overload, Hall fault, position error, motor temperature, shown by a blinking lamp | [1] |
| Price | no shop lists it on its own; ask the motors' seller for a set | |

## Using it

- **From ROS 2:** put it on the robot's CAN bus and drive it with [ros2_canopen](../../software/ros2-canopen.md), or write a small node for
  Modbus.
- **Emergency stop in two layers.** Give the input the emergency-stop function, so that both wheels brake under control, and cut the
  power with a contactor a moment later: [Size the power and the emergency stop](../../guides/size-the-power-and-the-emergency-stop.md).
- **Brake resistor:** ZLTECH advises one (5 Ω, 100 W) for more than 100 rpm or fast stops [1].
- **Before you buy,** ask the seller which motors its parameters are set for, and get the manual in English.

## Traps

- **The two inputs do nothing after power-on** until you set their function over the bus [1]. Test the emergency stop after every change of
  settings.
- **It may keep driving when the computer dies.** Object 2000h sets how long it waits for commands, and its default is 0 [2]. The manual
  does not say what 0 means: set a time, pull the plug, and see that the wheels stop.
- **An alarm stays** until software clears it.
- **It is tuned for ZLTECH's wheels.** Other hub motors may run badly or not at all.

## Alternatives

- [ODrive S1](odrive-s1.md), one for each motor: any motor, better documents, more work.
- The ZLAC8030L of the same family gives 30 A typical and 60 A peak, for larger wheels.

## Sources

1. [ZLAC8015D manual V1.03, 2024-03-25, kept by OpenAMRobot](https://github.com/openAMRobot/openamr-platform-hw/tree/main/datasheets/ZLTech/drivers/ZLAC8015D_Manuals), accessed 2026-12-23
2. [ZLAC8015D CANopen manual V1.08, in the same folder](https://github.com/openAMRobot/openamr-platform-hw/tree/main/datasheets/ZLTech/drivers/ZLAC8015D_Manuals), accessed 2026-12-23
