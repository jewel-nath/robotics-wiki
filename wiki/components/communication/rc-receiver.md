---
type: part
name: RC receivers
summary: "Receivers for a hand-held remote control: ExpressLRS with servo plugs or one serial wire, and FlySky. How to join them to servo outputs, a microcontroller or an autopilot, what they do when the link is lost, and why a radio stop is no emergency stop."
tags: [outdoor, safety, flight-control, esp32]
keywords: [rc, rc-receiver, remote-control, radio-control, expresslrs, elrs, crsf, sbus, ibus, ppm, pwm, flysky, afhds-2a, radiomaster, er6, rp3, failsafe, fcc, lbt, teleoperation, esc]
kind: rc-receiver
alternatives: [button-gamepad, radio-module]
evidence: researched
last_verified: 2026-12-25
---

# RC receivers

A person steers the robot with a model-maker's transmitter, without Wi-Fi, a computer or an operating system in between. That suits rovers and boats
outdoors, and the first drive of any robot.

**A radio stop is no emergency stop.** It works only while radio, receiver and program all work. A robot that can hurt somebody needs a
[button that cuts the power](../power/emergency-stop.md) as well.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Band (MHz) | Rate (Hz) | Supply (V) | Channels | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| ER6 | RadioMaster | — | — | 4.5-8.4 | 6 | 14.5 | 43 × 25 × 15 | PWM, CRSF, SBUS | [$24.99](https://www.radiomasterrc.com/products/er6-2-4ghz-elrs-pwm-receiver), 2026-12-25 | [2026-12-25](https://www.radiomasterrc.com/products/er6-2-4ghz-elrs-pwm-receiver) | ExpressLRS on 2.4 GHz. Reports the battery's voltage, 4 to 35 V. Set what each output does when the link is lost |
| RP3 V2 | RadioMaster | 2404-2479 | 25-1000 | 5 | — | 4.6 | 22 × 13 × 4 | CRSF | [$19.99](https://www.radiomasterrc.com/products/rp3-expresslrs-2-4ghz-nano-receiver), 2026-12-25 | [2026-12-25](https://www.radiomasterrc.com/products/rp3-expresslrs-2-4ghz-nano-receiver) | Reduced from $22.99. Sold in two versions, FCC and LBT; take the one for your region, and the same for the transmitter |
| FS-iA6B | FlySky | — | — | 4-8.4 | 6 | 10 | 47 × 26.2 × 15 | PWM, PPM, IBUS, SBUS | [$15](https://www.helidirect.com/products/flysky-ia6b-6ch-afhds-2a-receiver), 2026-12-25 | [2026-12-25](https://www.flysky-cn.com/ia6b-canshu) | 2.4 GHz with FlySky's own protocol AFHDS 2A. 500 to 1,500 m in the air, says the maker |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Job | Take | Why |
|---|---|---|
| A rover on servos and motor controllers for models | ER6 | six servo plugs, and it takes 4.5 to 8.4 V [1] |
| A microcontroller or an autopilot reads the sticks | RP3 V2 | all channels on one serial wire [2] |
| You already have a FlySky transmitter | FS-iA6B | speaks FlySky's own protocol, and no other [3] |

**Buy the transmitter first.** A receiver hears only its own protocol: ExpressLRS or FlySky's AFHDS 2A.

## Using it

- **Servo plugs give pulses** of 1 to 2 ms, which a servo or a motor controller for models reads directly.
- **CRSF, S.BUS and i-BUS are serial.** One pin of a microcontroller reads all channels. S.BUS is upside down compared with a usual serial port, so
  the chip must turn its input round.
- **Give one switch to "who drives":** by hand, or the computer. The microcontroller decides, not ROS, so that the hand still works when the computer
  hangs.
- **Region:** the RP3 is sold as FCC and as LBT [2]. LBT listens before it sends, as Europe asks. Transmitter and receiver need the same one.

## Traps

- **What happens when the link is lost?** Try it: lift the wheels, drive, turn the transmitter off.
- **The default of ExpressLRS stops only output 3.** It goes to its low end; every other output goes to 1,500 µs, half way [4]. A motor
  controller for one direction then runs at **half throttle**. One that goes forwards and backwards stops at 1,500 µs, but on output 3 it may drive
  **backwards at full speed**. Set `Failsafe Pos` for every output that moves something, to the value where that motor stands still.
- **"Last Position" and "No Pulses" exist too** [4]. The first drives on. The second leaves the decision to the motor controller.
- **Wrong voltage.** The RP3 wants 5 V [2], not the 7.4 V of a servo battery.
- **The range is that of an aeroplane.** FlySky's 500 to 1,500 m are in the air [3]. On the ground, behind a hill or a wall, it is far less.
- **2.4 GHz is shared** with the robot's Wi-Fi. Keep the two antennas apart, and put the Wi-Fi on 5 GHz.

## Alternatives

- [A gamepad](../displays-audio/button-gamepad.md): cheaper, for indoors, and it needs the robot's computer.
- [LoRa](radio-module.md): a few bytes over a long way, too slow to steer with.

## Sources

1. [RadioMaster: ER6](https://www.radiomasterrc.com/products/er6-2-4ghz-elrs-pwm-receiver), accessed 2026-12-25
2. [RadioMaster: RP3 V2](https://www.radiomasterrc.com/products/rp3-expresslrs-2-4ghz-nano-receiver), accessed 2026-12-25
3. [FlySky: FS-iA6B, specifications](https://www.flysky-cn.com/ia6b-canshu), accessed 2026-12-25
4. [ExpressLRS: PWM receivers and their failsafe](https://www.expresslrs.org/hardware/pwm-receivers/), accessed 2026-12-25
