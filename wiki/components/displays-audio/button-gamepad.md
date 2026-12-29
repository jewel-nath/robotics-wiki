---
type: part
name: Buttons, joysticks and gamepads
summary: "What people press on a robot or hold in the hand: a lit button for the shell, a button on I2C, a thumb joystick for a remote control of your own, and gamepads for a robot with a computer. How to read them, how the robot stops when you let go, and why none of them is an emergency stop."
tags: [beginner-friendly, raspberry-pi, ros2, arduino, safety]
keywords: [button, pushbutton, switch, debounce, qwiic, joystick, thumb-joystick, gamepad, controller, xbox, xpadneo, logitech, f710, f310, xinput, directinput, bluetooth, teleoperation, teleop, joy, deadman, dead-man-switch]
kind: [button, joystick]
alternatives: [rc-receiver, emergency-stop]
evidence: researched
last_verified: 2026-12-25
---

# Buttons, joysticks and gamepads

A button starts the robot without a laptop. A gamepad drives it on the first day, records demonstrations for learning, and takes over when the program goes
wrong.

**None of these is an emergency stop.** A button that a program reads does nothing when the program hangs, and a gamepad nothing when its battery is
empty. Use a [real one](../power/emergency-stop.md), which cuts the power by itself.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Button**

| Model | Maker | Rated current (A) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| 16 mm lit pushbutton, red (1439) | Adafruit | — | 4.6 | 18.1 × 18 × 29.4 | contact | [$1.50](https://www.adafruit.com/product/1439), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/1439) | Closed only while it is pressed. The LED needs a resistor of 220 to 1,000 Ω. It is no emergency stop |
| Qwiic Button, red LED | SparkFun | — | — | — | I2C | [$5.50](https://www.sparkfun.com/sparkfun-qwiic-button-red-led.html), 2026-12-25 | [2026-12-25](https://www.sparkfun.com/sparkfun-qwiic-button-red-led.html) | No soldering. The switch itself is 12 mm wide and rated for 50 mA |
| Rocker switch, 3 pins, 10 A (1406) | Pololu | 10 | — | 21.2 × 15.1 × 22.4 | contact | [$1.75](https://www.pololu.com/product/1406), 2026-12-25 | [2026-12-25](https://www.pololu.com/product/1406) | 10 A at 125 V AC; no figure for direct current. For an opening of 18.8 x 13 mm. Between the middle pin and an outer one it is on or off |

**Joystick**

| Model | Maker | Supply (V) | Mass (g) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| Analog thumb joystick (512) | Adafruit | up to 5 | 12 | analog, contact | [$5.95](https://www.adafruit.com/product/512), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/512) | Its signals go up to the supply, so feed it with 3.3 V on a 3.3 V board |
| F710 | Logitech | — | — | USB, radio 2 4 ghz | [$29.99](https://www.logitechg.com/en-us/shop/p/f710-wireless-gamepad), 2026-12-25 | [2026-12-25](https://www.logitechg.com/en-us/shop/p/f710-wireless-gamepad) | Reduced from $39.99. The F310 is the same idea with a cable, at half the price. Knows two modes, XInput and DirectInput |
| Xbox Wireless Controller | Microsoft | — | — | bluetooth | [$49.06](https://www.xbox.com/en-US/accessories/controllers/xbox-wireless-controller), 2026-12-25 | [2026-12-25](https://www.xbox.com/en-US/accessories/controllers/xbox-wireless-controller) | Reduced from $64.99. Two AA batteries, up to 40 hours, says the maker. Microsoft names no Linux; the free driver xpadneo is for it |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| Analog thumb joystick (512) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/512%20Analog%202-axis%20Joystick/512%20Analog%202-axis%20Joystick.step), licence MIT | 38.1 × 38.1 × 1.6 | 4 × Ø3.2, 30.48 × 30.48 apart, the first at (3.81, 3.81) | 19.4 above, 0 below | — |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Job | Take | Why |
|---|---|---|
| Start, pause, pair: a button in the shell | the 16 mm lit pushbutton | cheap, and its light shows the state |
| The same without soldering, or with few free pins | Qwiic Button | keeps presses in a list until the program reads them [1] |
| A remote control that you build | the analog thumb joystick | two axes and a click |
| Drive a robot with a Raspberry Pi, a Jetson or a PC | F710 | its own USB receiver, no pairing |
| The same over Bluetooth, for robots whose guide names it | Xbox Wireless Controller | [MicroBan](../../robots/microban.md), [Open Duck Mini](../../robots/open-duck-mini.md) and [XLeRobot](../../robots/xlerobot.md) use an Xbox pad |
| Outdoors, or without a computer | an [RC receiver](../communication/rc-receiver.md) | more range |

## Using it

- **A button joins its pin to ground.** Turn on the pin's pull-up resistor. Pressed then reads as 0.
- **A press bounces.** One push gives several pulses within some milliseconds. Wait about 20 ms before you believe a change.
- **The LED in the button** needs a resistor of its own, 220 to 1,000 Ω [2].
- **Analog sticks never rest at zero.** Read the middle at the start, and ignore the first 5 to 10 % around it.
- **In ROS 2** the node `joy` reads the gamepad and `teleop_twist_joy` turns it into speeds.
- **Hold to drive.** Make the robot move only while a shoulder button is held. Let go, and it stops.
- **Stop on silence.** The base must stop by itself when no new command has come for about half a second: battery empty, out of range, Wi-Fi gone.

## Traps

- **The light in the button is not the switch.** It has two contacts for each [2]. Wired the wrong way, the LED burns out.
- **Two modes, two orders of the buttons.** The F710 knows XInput and DirectInput [3]. Set it to one, and mark the switch with tape. Otherwise "stop"
  is suddenly on another button.
- **Xbox pads over Bluetooth on Linux:** Microsoft names only Windows, iOS and Android [4]. The free driver
  [xpadneo](https://github.com/atar-axis/xpadneo) is made for it and wants kernel 5.18 or newer [5].
- **A 5 V joystick on a 3.3 V board** gives the pin up to 5 V. Feed the joystick with 3.3 V.
- **A big red button that is not a stop** will be hit in an emergency. Take another colour, or make it a real one.

## Alternatives

- [RC receivers](../communication/rc-receiver.md): for outdoors and for robots without Linux.
- [A leader arm](../../guides/choose-a-low-cost-arm.md): better than any stick for moving an arm.

## Sources

1. [SparkFun: Qwiic Button](https://www.sparkfun.com/sparkfun-qwiic-button-red-led.html), accessed 2026-12-25
2. [Adafruit: 16 mm lit pushbutton](https://www.adafruit.com/product/1439), accessed 2026-12-25
3. [Logitech G: F710](https://www.logitechg.com/en-us/shop/p/f710-wireless-gamepad), accessed 2026-12-25
4. [Xbox: Wireless Controller](https://www.xbox.com/en-US/accessories/controllers/xbox-wireless-controller), accessed 2026-12-25
5. [xpadneo: README](https://github.com/atar-axis/xpadneo), accessed 2026-12-25
