---
type: part
name: Ready-made grippers and hands
summary: "Claws and a hand that come out of a bag, for a robot that must hold something this week: which one opens how far, what the maker's grams mean, which servo closes it without burning, and when a printed gripper is the better one."
tags: [low-cost, beginner-friendly]
keywords: [gripper, claw, robot-hand, bigclaw, uhand, plastic-gripper, parallel-gripper, mechanical-gripper, ldx-335, hts-21h, hiwonder, end-effector, opening-width, payload]
kind: gripper
alternatives: [pwm-servo, hiwonder-yahboom-bus-servo]
evidence: vendor-claim
last_verified: 2026-12-29
---

# Ready-made grippers and hands

For an arm or a small car of your own that must hold something, without a printer. For an arm that learns from demonstrations look first at [Choose a gripper for a desk arm](../../guides/choose-a-gripper-for-a-desk-arm.md):
there the shared recordings decide.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Supply (V) | Stall current (A) | Opening (mm) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| Plastic gripper, without servo | — | — | 54 | 49 | — | — | [$9.99](https://www.hiwonder.com/products/plastic-gripper), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/plastic-gripper) | The maker writes 800 g twice, as the load and as the clamping force, 7.8 N. For a servo of standard size, which is not in the bag |
| BigClaw, without servo | — | — | 86 | 96 | 115 × 57 × 69 | — | [$16.99](https://www.hiwonder.com/products/bigclaw-mechanical-gripper), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/bigclaw-mechanical-gripper) | The maker writes 500 g twice, as the load and as the clamping force, 4.9 N. With the LDX-335 servo $29.99 and 162 g |
| Green robot gripper with LDX-335MG servo | 6-8.4 | 1.3 | 132 | 136 | 88 × 57 × 60 | PWM | [$39.99](https://www.hiwonder.com/products/green-robot-gripper), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/green-robot-gripper) | The servo is in it. No load is named |
| uHand, left or right | 4.8-6 | — | — | 191 | 165 × 90 | PWM | [$99.99](https://www.hiwonder.com/products/uhand), 2026-12-29 | [2026-12-29](https://www.hiwonder.com/products/uhand) | Five LFD-01 servos of 0.14 N·m with plastic gears. No board, no feedback. No load is named |
<!-- models:end -->

All of them are Hiwonder's, because its catalogue is the one that we have read for this page. Lines without a source number are the wiki's own advice.

## Which one

| You hold | Take | Why |
|---|---|---|
| blocks, small boxes, a pen | the plastic gripper | its jaws stay parallel, it is the lightest and the cheapest. Opens 54 mm |
| a cup, an apple, a can | BigClaw | the same movement, 86 mm, in aluminium |
| a ball or a large cup | the green gripper | 132 mm, and its servo is in it |
| nothing heavy: waving, counting, rock paper scissors | uHand | five fingers, one servo each. For real work with fingers see [open hands](../../papers/hands.md) |

**Two more of the shop close round the thing** with curved, wavy jaws: a black one of aluminium and glass fibre, and one of aluminium alone. The shop gives them openings of 193.5 and 230 mm [1], measured in a way that it does not explain. We have no row for them for that reason. A small one of metal, the [picking gripper](https://www.hiwonder.com/products/metal-picking-gripper), opens 55 mm and has 67 g without a servo; it costs less than BigClaw.

## Using it

- **Buy it without a servo and choose that yourself.** The claws are made for one of standard size, about 40 x 20 x 40 mm. A [bus servo for grippers](../motors/hiwonder-yahboom-bus-servo.md) such as the HTS-21H has that size, tells how far the jaws are closed, and takes only 0.6 A when it is blocked. Compare its drawing with the holes first; nobody here has put the two together.
- **Stop closing when the jaws stop moving.** A gripper that holds something is a servo that is blocked, for as long as it holds. With a [hobby servo](../motors/pwm-servo.md) your program cannot see that: close to an angle that you have tried, not to zero.
- **Soft pads** double what the same force can hold: [the sum](../../guides/choose-a-gripper-for-a-desk-arm.md#how-much-force).
- **Weight at the hand** is paid at the shoulder: BigClaw with its servo is 162 g [2], more than the whole hand of an SO-101.

## Traps

- **"500 g" is most likely the force, not the load.** The text of the shop calls the same number "grab weight" that its drawing calls "maximum clamping force": 500 g for BigClaw, 4.9 N, and 800 g for the plastic claw, 7.8 N [1][2]. By [our formula](../../guides/choose-a-gripper-for-a-desk-arm.md#how-much-force) that lifts about 115 and 185 g safely with bare jaws, twice as much with soft pads (computed). Lift your own thing before you believe more.
- **None of them fits an SO-101 as it comes:** no maker's drawing shows a mount for it, their servo has another shape than an STS3215, and the shared recordings are of another hand.
- **One servo, two tables.** On the pages of the plastic claw and of BigClaw a picture gives the LDX-335 20 kg·cm and 1.0 A; the page of the green gripper gives it 8 kg·cm and 1.3 A [2][3]. Plan with 8.
- **The fingers of the uHand are weak:** its servos have 0.14 N·m each, with plastic gears [4]. It comes without a board, for one hand, left or right.
- **When the power goes, everything here lets go.**

## Alternatives

- **Printed ones,** soft or parallel, with files to change: [compared](../../guides/choose-a-gripper-for-a-desk-arm.md#options-compared).
- [Robonine's parallel gripper](../../robots/robonine-parallel-gripper.md): when you need force.

## Sources

1. [Hiwonder: plastic gripper](https://www.hiwonder.com/products/plastic-gripper), [black metal gripper](https://www.hiwonder.com/products/black-metal-mechanical-gripper) and [aluminium gripper](https://www.hiwonder.com/products/silver-aluminum-alloy-gripper), accessed 2026-12-29
2. [Hiwonder: BigClaw](https://www.hiwonder.com/products/bigclaw-mechanical-gripper), accessed 2026-12-29
3. [Hiwonder: green robot gripper](https://www.hiwonder.com/products/green-robot-gripper), accessed 2026-12-29
4. [Hiwonder: uHand](https://www.hiwonder.com/products/uhand), accessed 2026-12-29
