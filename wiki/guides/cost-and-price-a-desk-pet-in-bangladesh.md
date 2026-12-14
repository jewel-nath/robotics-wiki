---
type: guide
name: Cost and price a desk pet in Bangladesh
summary: What it costs to make, import, certify, sell and run an ESP32 desk pet sold in Bangladesh, and what price is fair - Waveshare boards against your own PCB, import tax by HS code, BTRC and data-law duties, courier and Daraz fees, the monthly cost of LLM voice per user, and the local and AliExpress prices to beat.
tags: [desktop-pet, pricing, cost, bom, bangladesh, import-duty, hs-code, btrc, pdpo, daraz, courier, jlcpcb, injection-moulding, 3d-printing, voice-assistant, tts, stt, claude, xiaozhi, aliexpress]
question: What does it cost to make, import, certify, sell and run a desk pet in Bangladesh, and what price is fair for its features?
options: ["Waveshare ESP32-S3-Touch-LCD-1.54 bought per unit", "own PCB assembled at JLCPCB", "reflash a ready Chinese voice box", "voice included", "voice as a monthly plan", "voice with the buyer's own API key"]
recommendation: "Sell a first batch on Waveshare boards at about Tk 4,490 as made-to-order pre-orders, get the HS code ruled before shipping, and move to your own JLCPCB board at 500-1,000 units to reach about Tk 2,990-3,690; keep pomodoro, time tracking, tasks and the dashboard working offline at no running cost, and sell voice as a capped quota or a small monthly plan on a cheap stack (about Tk 111 per user per month at 5 minutes a day)."
evidence: researched
last_verified: 2026-11-29
sources:
  - {url: "https://bangladeshcustoms.gov.bd/trade_info/operating_center", title: "Bangladesh Customs operative tariff", accessed: 2026-11-29}
  - {url: "https://bangladeshcustoms.gov.bd/trade_info/duty_calculator?hscode=85176290", title: "Bangladesh Customs duty calculator", accessed: 2026-11-29}
  - {url: "https://www.bb.org.bd/econdata/exchange_rate/exchange_rate_08_11_2026.pdf", title: "Bangladesh Bank exchange rate, 8 Nov 2026", accessed: 2026-11-29}
  - {url: "https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869", title: "Waveshare ESP32-S3-Touch-LCD-1.54 with battery (SKU 33869)", accessed: 2026-11-29}
  - {url: "https://jlcpcb.com/help/article/pcb-assembly-price", title: "JLCPCB: PCB assembly price", accessed: 2026-11-29}
  - {url: "https://www.lcsc.com/product-detail/C2913202.html", title: "LCSC: ESP32-S3-WROOM-1-N16R8", accessed: 2026-11-29}
  - {url: "https://www.rapiddirect.com/blog/injection-molding-costs/", title: "RapidDirect: injection moulding costs (2026)", accessed: 2026-11-29}
  - {url: "https://topchinafreight.com/?p=35923", title: "Top China Freight: China to Bangladesh shipping", accessed: 2026-11-29}
  - {url: "https://www.nemko.com/blog/updates-on-regulations-for-telecom-equipment-in-bangladesh", title: "Nemko: Bangladesh telecom equipment rules (2025)", accessed: 2026-11-29}
  - {url: "https://www.thedailystar.net/node/1567369", title: "Daily Star: BTRC fees for IoT importers (2018)", accessed: 2026-11-29}
  - {url: "https://mahbub-law.com/key-highlights-of-the-personal-data-protection-ordinance-2025-for-businesses", title: "Mahbub & Co: Personal Data Protection Ordinance 2025", accessed: 2026-11-29}
  - {url: "https://pathao.com/courier/", title: "Pathao courier rates", accessed: 2026-11-29}
  - {url: "https://www.alibabacloud.com/help/en/model-studio/model-pricing", title: "Alibaba Model Studio pricing", accessed: 2026-11-29}
  - {url: "https://cloud.google.com/text-to-speech/pricing", title: "Google Cloud Text-to-Speech pricing", accessed: 2026-11-29}
  - {url: "https://elevenlabs.io/pricing/api", title: "ElevenLabs API pricing", accessed: 2026-11-29}
  - {url: "https://deepgram.com/pricing", title: "Deepgram pricing", accessed: 2026-11-29}
  - {url: "https://platform.claude.com/docs/en/about-claude/pricing", title: "Anthropic: Claude pricing", accessed: 2026-11-29}
  - {url: "https://www.hetzner.com/cloud/regular-performance", title: "Hetzner Cloud prices", accessed: 2026-11-29}
  - {url: "https://docs.ai-thinker.com/en/aipi-palchatv2/FAQ.html", title: "AI-Thinker FAQ: xiaozhi commercial licences", accessed: 2026-11-29}
  - {url: "https://baksho.tech/shop", title: "Baksho desk toy (Bangladesh)", accessed: 2026-11-29}
  - {url: "https://jamaibouelectronics.com/", title: "Jamai Bou Electronics: Tuki and Toka Pair (Bangladesh)", accessed: 2026-11-29}
  - {url: "https://www.aliexpress.com/item/1005011937388372.html", title: "AliExpress: ESP32-S3 AI voice chat robot, 1.54-inch desktop companion", accessed: 2026-11-29}
  - {url: "https://www.aliexpress.com/item/1005012210264651.html", title: "AliExpress: Waveshare ESP32-S3-Touch-LCD-1.54", accessed: 2026-11-29}
  - {url: "https://www.daraz.com.bd/tag/ai-desktop-robot/", title: "Daraz: AI desktop robot listings", accessed: 2026-11-29}
---

# Cost and price a desk pet in Bangladesh

What a palm-sized ESP32 desk pet costs to make, bring in, certify, sell and run, and what price is
fair for its features, for a maker who wants many buyers and only a small profit. It builds on
[desktop pets and focus companions](../applications/desktop-pets.md) and the
[desk pet board guide](choose-a-desk-pet-board-and-parts.md). Taka figures use Tk 124.35 per USD,
Bangladesh Bank's 8 Nov 2026 rate (search summary) [3]. "(calc)" marks arithmetic from the cited
figures, "(assumption)" a planning input to change. AliExpress prices are what a visitor in
Bangladesh saw on 2026-11-29, before tax, and many were first-order deals.

## Short answer

- **The hardware alone will not win; the software will.**
  - AliExpress sells ESP32-S3 talking pets from Tk 1,714, and a cased 1.54" "AI desktop
    companion" with a battery for Tk 2,295 plus Tk 801 shipping [22]. Its buyer review complains
    that the software is mostly Chinese.
  - Daraz voice boxes sit mostly at Tk 5,500–6,300 (search summary) [24].
  - Local handmade toys sell at Tk 1,990 (Baksho [20]) and Tk 2,999 (Tuki [21]).
  - Win on English and later Bangla software, time tracking, tasks, the dashboard, local
    support and design.
- **Unit cost:**
  - **First 100, on Waveshare boards:** about Tk 3,630–5,000 (calc). The board alone lands at
    Tk 3,371–4,732, depending on the HS code customs picks [1][4].
  - **At 500–1,000 units, on your own JLCPCB board:** about Tk 2,580–4,220 (calc) [5]. Some
    parts are still unpriced.
- **Fair price with a small margin:**
  - **First batch:** about Tk 4,490 with full import duty, as made-to-order pre-orders; both
    Bangladeshi sellers already work made-to-order with an advance. A 10–20 unit batch brought
    in by courier with duty not counted costs about Tk 2,295–2,480 a unit, so Tk 2,790–2,990
    works (calc, see "A worked price").
  - **Volume:** about Tk 2,990–3,690 once your own board and a 39.75% HS code are confirmed (calc).
- **Voice is a running cost, so keep the core free of it.** On a cheap stack (Qwen speech-to-text,
  Claude Haiku 5.5, Qwen text-to-speech), 5 / 15 / 30 minutes of chat a day costs about
  Tk 111 / 331 / 662 per user per month (calc) [13][17]. One year at 15 minutes a day costs
  about Tk 3,970, as much as the device.
  - Make pomodoro, time tracking, tasks and the dashboard work with no paid service.
  - Sell voice as a capped quota or a small monthly plan.
- **Do not ship on xiaozhi.me's free tier.** It is offered to personal users, and a xiaozhi
  hardware seller says commercial use needs paid, device-bound licences [19]. Self-host the MIT
  [xiaozhi-esp32-server](https://github.com/xinnan-tech/xiaozhi-esp32-server).
- **Get these quoted before you set a price:**
  - an HS classification ruling
  - Waveshare's volume price
  - the BTRC fees
  - a touch panel price for your own board

## What decides it

- **The HS code can double the tax.** Total tax incidence (TTI) from the operative tariff [1][2]:
  - **The finished pet:** 39.75% as "other electrical apparatus" (8543.70.90), 64.25% as
    "reception/transmission apparatus" (8517.62.90), or 96.1% as a toy (9503.00.90).
  - **Parts:** bare PCBs 29.63%; IC modules and parts 35.75–39.75%; displays, mics, speakers and
    lithium cells 64.25%.
  - **Buy these locally:** USB cables are taxed 96.1%, boxes 80.18% and plastic cases 108%.
- **Freight:** air freight from China costs USD 5–9/kg [8], about USD 0.75–1.35 for a 150 g
  packed pet (calc). Ask the forwarder for the lithium-battery surcharge.
- **Volume decides the case.** 3D printing costs about $1–4 a shell (calc). Two aluminium moulds
  cost $4,000–10,000, which is $4–10 a unit at 1,000 [7]. Mould only after demand is proven.
- **Radio approval.** An importer of Wi-Fi and Bluetooth equipment needs a BTRC vendor enlistment
  certificate (valid 2 years) and a NOC for each shipment. No small-business exemption was found
  [9]. The current fee is unknown; it was Tk 25,000 in 2018 [10].
- **Data law.** The Personal Data Protection Ordinance 2025 needs explicit, revocable consent and
  parental consent for children, and bans profiling children [11]. Voice that identifies a person
  can count as biometric data. Its duties start around May 2027.
- **Selling costs.**
  - **Courier:** Pathao charges Tk 60 inside Dhaka and Tk 110 outside, up to 500 g, plus 1% COD [12].
  - **Daraz:** commission depends on the category, 12.9% for computer accessories (third-party
    figure), plus 15% VAT on it. That is about Tk 444 on a Tk 2,990 sale (calc).
- **What buyers pay for** (global price-feature map, 30 products):
  - Movement earns the biggest premium, and this pet does not move.
  - LLM voice earns little extra, and USD 199+ AI gadgets keep few daily users: Rabbit sold
    over 100,000 R1s, and about 5,000 were used daily
    ([9to5Google](https://9to5google.com/2024/09/26/rabbit-5000-people-use-the-r1-daily/)).
  - Flip time tracking is the one productivity feature sold on its own (TimeFlip2, USD 59.99,
    [RobotShop](https://www.robotshop.com/products/timeflip-timeflip2-smart-time-tracker-bluetooth),
    search summary).
  - Apps, dashboards, pomodoro and task lists are expected free, and subscriptions draw backlash.

## Options compared

### How to make it

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| Waveshare ESP32-S3-Touch-LCD-1.54, touch + 1000 mAh battery | USD 17.97 at 4+ [4]; AliExpress Tk 2,476 first-order deal, Tk 4,387 regular, plus Tk 908 shipping [23]; landed Tk 3,371 / 3,963 / 4,732 at 39.75 / 64.25 / 96.1% TTI (calc) | Everything on one board; xiaozhi support; no PCB design | No published bulk price. The square case comes with the board (the author's own check; the page's package list does not show it) | First 50–100 units |
| Own PCB at JLCPCB (Standard PCBA) | Known parts + assembly USD 12.7 (100), 10.4 (500), 9.8 (1,000) (calc) [5][6]; touch panel, mics, amplifier, charger and passives still unpriced | Cheapest at volume; your own size and layout; a certified module keeps radio testing simple | Setup USD 25.56, stencil USD 8.21, fixtures USD 164 from 500 pcs [5]; design and test time | 500+ units |
| Reflash a ready Chinese voice box | Tk 2,295 + Tk 801 shipping per unit [22] | Case, battery and screen done | Weak differentiation, unknown firmware licences, no control of supply | A quick demo, not a product |

### How to pay for voice

Per user per month, assuming half of each voice-minute is the user and half the pet, two turns a
minute and 1,500 tokens of context a turn, with no prompt caching (assumptions):

| Stack | 5 min/day | 15 min/day | 30 min/day |
|---|---|---|---|
| Cheapest legit: Qwen ASR + Claude Haiku 5.5 + Google Standard TTS [13][14][17] | USD 0.48 (Tk 60) | USD 1.44 (Tk 179) | USD 2.89 (Tk 359) |
| Cheap: Qwen ASR + Claude Haiku 5.5 + Qwen TTS [13][17] | USD 0.89 (Tk 111) | USD 2.66 (Tk 331) | USD 5.32 (Tk 662) |
| Premium: Deepgram + Claude Sonnet 5.5 + ElevenLabs Flash [15][16][17] | USD 4.14 | USD 12.42 | USD 24.84 |
| Qwen realtime omni (audio token rate unconfirmed) [13] | USD 0.26–0.42 | USD 0.78–1.26 | USD 1.57–2.51 |

- Text-to-speech is 56–88% of each pipeline's bill, so the voice you choose sets the price.
- One EUR 7.99 Hetzner server covers the audio traffic of thousands of users [18]. How many
  sessions it carries at once has to be load-tested.

Ways to sell voice:
- **A quota built into the price:** 5 minutes a day for 3 months adds about Tk 332 (calc).
- **A monthly plan:** about Tk 149 for 5 minutes a day covers the cheap stack with room for
  payment fees (calc).
- **The buyer's own API key:** zero cost for you; suits technical users.

### Prices to beat in Bangladesh and on AliExpress

| Product | Price | What it has | What it lacks |
|---|---|---|---|
| Baksho (handmade, BD) [20] | Tk 1,990 (Tk 2,490 regular) + delivery | 128×64 OLED face, 36 expressions, mood memory, motion sensor, vibration, pomodoro, games, battery | Wi-Fi, app, time tracking, tasks, voice |
| Tuki / Toka Pair (handmade, BD) [21] | Tk 2,999 (Tk 3,500 regular) / Tk 6,500 a pair | Screen face, head pat, Wi-Fi, hearts and messages from a phone, colours, engraving | Battery (not stated), timers, tasks, voice |
| FEIYASI pomodoro flip cube (BD shops) | Tk 1,499–1,699 ([Apple Gadgets](https://www.applegadgetsbd.com/product/gravity-sensor-pomodoro-timer)) | Flip-to-start timer | History, app, face |
| AliExpress gravity pomodoro cube | Tk 136–641 ([AliExpress search](https://www.aliexpress.com/w/wholesale-pomodoro-timer.html)) | Flip timer | Everything else |
| AliExpress xiaozhi voice boards with a 1.28" screen | Tk 1,714–1,847, three of them 1K+ sold ([AliExpress search](https://www.aliexpress.com/w/wholesale-xiaozhi-ai.html)) | Voice chat, round screen | Case, battery, productivity features |
| AliExpress cased 1.54" AI companion [22] | Tk 2,295 + Tk 801 shipping | Voice chat, battery, case | English software, productivity, support |
| Daraz xiaozhi and chatbot boxes [24] | Tk 3,075–12,375, mostly 5,500–6,300 (search summary) | Voice chat | Warranty, productivity features |
| Ulanzi TC001 pixel clock | Tk 5,800 ([Ultratech](https://www.ultratech.com.bd/ulanzi-tc001-smart-pixel-clock)) | Pixel display, pomodoro mode | Face, voice, tasks |
| EMO-style clones and Eilik on Daraz | Tk 13,000–38,520 (search summary, [Daraz](https://www.daraz.com.bd/tag/eilik-robot-and-emo-robot/)) | Movement | Productivity |

The Bangladesh market has no device that combines a pet face with pomodoro, time tracking, a
task list and a dashboard.

## A worked price

Per unit, before the box and selling costs (calc from the tables above):

| Line | First 100 (Waveshare board) | 1,000 (own PCB) |
|---|---|---|
| Board or assembled PCB, landed | Tk 3,371–4,732 | Tk 2,278–3,094, with a USD 2–4 allowance for unpriced parts (assumption) |
| Case | Tk 0, it comes with the board | Tk 264–1,082 printed; local printing may be cheaper (price unknown) |
| Flashing, test, packing labour | Tk 10–20 | Tk 10–20 |
| BTRC enlistment share, at the 2018 Tk 25,000 | Tk 250 | Tk 25 |
| **Total** | **Tk 3,630–5,000** | **Tk 2,580–4,220** |

- **First 100:** the likely case is a 64.25% code with Waveshare's case, about Tk 4,220. A
  Tk 4,490 price leaves about 6%.
- **At 1,000 units:** at about Tk 2,580–3,320, a Tk 2,990–3,690 price leaves about 10–15%.
- **On Daraz:** add about 14.8% for commission and VAT.

**A small batch of 10–20 carried in by a consolidating courier**, with shipping at Tk 50–100 a
unit and no duty counted (assumptions; customs can still assess courier parcels):

| Line | Waveshare board, bought from Waveshare | Own PCB (later) |
|---|---|---|
| Board | Tk 2,235–2,361 (USD 17.97–18.99 [4]); AliExpress regular is Tk 4,387 [23] | Tk 1,467–2,077 (USD 11.8–16.7 with the allowance) |
| Shipping | Tk 50–100 | Tk 50–100 |
| Case | Tk 0, it comes with the board | Tk 124–510, 3D printed |
| Labour | Tk 10–20 | Tk 10–20 |
| **Total** | **Tk 2,295–2,480** | **Tk 1,650–2,710** |

At Tk 2,490 the first batch leaves 0–8%, at Tk 2,790 11–18%, and at Tk 2,990 17–23% (calc).

## When the answer changes

- **Customs rules it a toy (96.1%):** import parts and assemble locally (29.6–39.75%), or rethink
  the price.
- **Waveshare gives a bulk discount of about 30%:** the first batch lands at Tk 2,416–3,390 a board
  (calc), and the Tk 2,990 price comes within reach without your own PCB.
- **Voice gets heavy use:** cap the minutes, move to the cheapest legit TTS, or offer
  bring-your-own-key.
- **Selling abroad later:** FCC testing with a pre-certified module costs about USD 3,000–10,000,
  and CE radio testing about USD 2,800 (search summaries).

## Sources

1. [Bangladesh Customs operative tariff](https://bangladeshcustoms.gov.bd/trade_info/operating_center), accessed 2026-11-29
2. [Bangladesh Customs duty calculator](https://bangladeshcustoms.gov.bd/trade_info/duty_calculator?hscode=85176290), accessed 2026-11-29
3. [Bangladesh Bank exchange rate, 8 Nov 2026](https://www.bb.org.bd/econdata/exchange_rate/exchange_rate_08_11_2026.pdf), accessed 2026-11-29
4. [Waveshare ESP32-S3-Touch-LCD-1.54 with battery (SKU 33869)](https://www.waveshare.com/esp32-s3-lcd-1.54.htm?sku=33869), accessed 2026-11-29
5. [JLCPCB: PCB assembly price](https://jlcpcb.com/help/article/pcb-assembly-price), accessed 2026-11-29
6. [LCSC: ESP32-S3-WROOM-1-N16R8](https://www.lcsc.com/product-detail/C2913202.html), accessed 2026-11-29
7. [RapidDirect: injection moulding costs (2026)](https://www.rapiddirect.com/blog/injection-molding-costs/), accessed 2026-11-29
8. [Top China Freight: China to Bangladesh shipping](https://topchinafreight.com/?p=35923), accessed 2026-11-29
9. [Nemko: Bangladesh telecom equipment rules (2025)](https://www.nemko.com/blog/updates-on-regulations-for-telecom-equipment-in-bangladesh), accessed 2026-11-29
10. [Daily Star: BTRC fees for IoT importers (2018)](https://www.thedailystar.net/node/1567369), accessed 2026-11-29
11. [Mahbub & Co: Personal Data Protection Ordinance 2025](https://mahbub-law.com/key-highlights-of-the-personal-data-protection-ordinance-2025-for-businesses), accessed 2026-11-29
12. [Pathao courier rates](https://pathao.com/courier/), accessed 2026-11-29
13. [Alibaba Model Studio pricing](https://www.alibabacloud.com/help/en/model-studio/model-pricing), accessed 2026-11-29
14. [Google Cloud Text-to-Speech pricing](https://cloud.google.com/text-to-speech/pricing), accessed 2026-11-29
15. [ElevenLabs API pricing](https://elevenlabs.io/pricing/api), accessed 2026-11-29
16. [Deepgram pricing](https://deepgram.com/pricing), accessed 2026-11-29
17. [Anthropic: Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing), accessed 2026-11-29
18. [Hetzner Cloud prices](https://www.hetzner.com/cloud/regular-performance), accessed 2026-11-29
19. [AI-Thinker FAQ: xiaozhi commercial licences](https://docs.ai-thinker.com/en/aipi-palchatv2/FAQ.html), accessed 2026-11-29
20. [Baksho desk toy (Bangladesh)](https://baksho.tech/shop), accessed 2026-11-29
21. [Jamai Bou Electronics: Tuki and Toka Pair (Bangladesh)](https://jamaibouelectronics.com/), accessed 2026-11-29
22. [AliExpress: ESP32-S3 AI voice chat robot, 1.54-inch desktop companion](https://www.aliexpress.com/item/1005011937388372.html), accessed 2026-11-29
23. [AliExpress: Waveshare ESP32-S3-Touch-LCD-1.54](https://www.aliexpress.com/item/1005012210264651.html), accessed 2026-11-29
24. [Daraz: AI desktop robot listings](https://www.daraz.com.bd/tag/ai-desktop-robot/), accessed 2026-11-29
