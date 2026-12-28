---
type: guide
name: Import electronics and robot parts into Bangladesh
summary: What a student, a maker or a small company pays and needs to bring boards, motors, lidars, batteries and finished robots into Bangladesh - the tax for each kind of part from the customs' own calculator, two customs rulings that matter for robots, express courier against cargo agent against your own import licence, radio permits, battery rules, and paying abroad.
tags: [bangladesh]
keywords: [import, customs, import-duty, hs-code, tti, advance-ruling, courier, dhl, fedex, cargo-agent, irc, bin, vat, btrc, noc, lithium-battery, jlcpcb, aliexpress, de-minimis, pcb, robot-parts, drone, caab, civil-aviation-rules]
question: How do I bring electronics and robot parts into Bangladesh, and what do the taxes, papers and freight cost?
options: ["buy in Bangladesh", "express courier in your own name", "post", "door-to-door cargo agent", "air cargo with your own import licence", "sea freight"]
recommendation: "Buy batteries, cables, screws and boxes in Bangladesh: they carry the highest tax. Bring a few boards and parts by express courier and count on 30 to 65 percent tax plus the courier's fee. Use a door-to-door agent for 10 to 100 kg when you need no import papers, and your own import licence with a clearing agent once you sell in quantity and want the VAT back. Ask customs for a ruling before the first large order."
evidence: researched
last_verified: 2026-12-28
---

# Import electronics and robot parts into Bangladesh

For students, makers and small companies who order parts from China or elsewhere. The part on drones is of 2026-12-28. The tax rates were read on 2026-12-24
from the customs' own calculator, for the budget year 2026-27. They change every June. This is a builder's guide, not
legal advice: before a large order ask a clearing agent (C&F agent).

## Short answer

- **Nearly everything is taxed, and mostly at 28 to 65 %** of the price with freight and insurance. A bare circuit board
  pays 29.63 %, a sensor 28.73 %, a small computer 17.88 %, a lithium battery or a screen 64.25 %, a USB cable or a bag
  of steel screws 96.1 % [1].
- **Buy the worst ones here:** batteries, cables, screws, boxes, plastic cases. A local shop has already paid.
- **A few boards or parts:** express courier. You pay the tax at the door, and the courier's fee for handling it, at
  least $14 at DHL [2].
- **10 to 100 kg without an import licence:** a door-to-door agent, by weight. You get no import papers, so no tax back.
- **You sell in quantity:** your own import licence. Then only a part of the tax is lost: 10 % on a board instead of
  39.75 %.
- **Ask first.** Customs decides the code of your goods, and the code decides the tax. A ruling in advance is possible,
  but the two read here took seven and nine months.

## What it costs, part by part

The tax is worked out on the price with freight and insurance. **Total** is what you pay at the border. **Lost** is what
stays lost for a company with a VAT number: the VAT and the advance taxes come back to it later [3]. The codes are our
reading of the tariff, not a decision of customs.

| Goods | Likely code | Total [1] | Lost [4] |
|---|---|---|---|
| Bare circuit board | 8534.00.00 | 29.63 % | 5 % |
| Small computer such as a Raspberry Pi | 8471.50.90 | 17.88 % | 5 % |
| Development board, controller, sensor board | 8543.70.90 | 39.75 % | 10 % |
| Wi-Fi module | 8517.79.00, by the [ruling below](#two-rulings-worth-knowing) | 35.75 % | 10 % |
| A finished device whose job is radio | 8517.62.90 | 64.25 % | 30 % |
| Chips and processors | 8542.31.90 | 39.75 % | 10 % |
| Measuring instruments; lidar as a rangefinder | 9031.80.00; 9015.10.00 | 28.73 % | 1 % |
| Motor up to 37.5 W; larger DC motor up to 1,200 W | 8501.10.90; 8501.31.00 | 45.88 %; 58.13 % | 15 %; 25 % |
| Screen module, microphone, speaker, amplifier | 8524.91.00; 85.18 | 64.25 % | 30 % |
| Lithium-ion battery | 8507.60.00 | 64.25 % | 30 % |
| Industrial robot; 3D printer for plastic | 8428.70.00; 8485.20.00 | 28.73 % | 1 % |
| Drone of 250 g to 7 kg; under 250 g | 8806.22.00; 8806.21.00 | 58.13 %; 64.25 % | 25 %; 30 % |
| 3D printing filament | 3916.90.90 | 33.63 % | 5 % |
| Printed boxes | 4819.10.00 | 80.18 % | 43 % |
| Cable with plugs; steel screws and bolts; toys | 8544.42.00; 7318.15.90; 9503.00.90 | 96.1 % | 56 % |

**How a total is made:** customs duty and regulatory duty on the value; supplementary duty on top; then 15 % VAT and 7.5
% advance tax on the sum; and 5 % advance income tax on the value [3]. For a development board: 10 + 16.5 + 8.25 + 5 =
39.75 %.

### Two rulings worth knowing

Customs publishes its rulings: 264 of them, from 2016 to February 2026 [5]. **None names a development board, an Arduino
or a drone.** Two help robot builders:

- **A transport robot is not an "industrial robot".** For a driverless warehouse vehicle (AGV) the importer asked for
  8428.70 and got 8428.90.00, "other lifting and handling machinery". The tax is the same today, 28.73 % [6].
- **Wi-Fi modules and LAN cards are "parts" of radio equipment,** 8517.79.00, not finished radio devices. That is 35.75
  % instead of 64.25 % [7].

A ruling binds customs only for the company that asked, for 18 months. For you it is a good argument, not a right. You
may ask for your own: the form and the list of papers are on
[the customs' page](https://bangladeshcustoms.gov.bd/trade_info/classification).

## Options compared

| Option | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| **Buy in Bangladesh** | dearer than abroad, with the tax already in it | today, no papers, somebody to go back to | small choice; new parts come late | batteries, cables, screws, common boards |
| **Express courier** (DHL, FedEx, UPS) | JLCPCB asked $34 by DHL and $25 by FedEx for 0.4 kg, $91 and $99 for 5.5 kg [8]; then tax and the fee | 3 to 7 days, tracked, cleared for you | under 30 kg; paid goods are taxed from the first taka | boards from a factory, samples, urgent parts |
| **Post** | $11 for 0.4 kg from JLCPCB, 12 to 18 days, goods up to $150 [8] | cheapest for light things | slow, and may wait in customs without news | bare boards, small parts |
| **Door-to-door agent** | from Tk 760 a kg by air [9]; for "sensitive" goods, electronics among them, Tk 950 to 1,200 [10] | no licence needed; one price | higher for batteries. No import paper, so no VAT back and no proof of tax for goods you sell | 10 to 100 kg for a workshop |
| **Your own licence and a clearing agent** | licence from Tk 5,000 a year [11], agent and airport fees each time | VAT and advance taxes come back; clean papers | trade licence, tax and VAT numbers, bank | regular orders, anything you sell |
| **Sea** | from Tk 120 a kg, 20 to 30 days [9] | cheap by weight | slow; volume counts | batteries, metal, furniture for a lab |

**Ask an agent in writing** whether duty is included, on what declared value, and what happens if customs asks for more.
A price by weight that covers 40 % tax on goods worth $100 a kilogram is only possible if somebody declares less, and
you stand behind that parcel.

## Small parcels and gifts

- Goods worth less than **Tk 4,000**, freight and insurance not counted, enter without tax since 2 June 2025 (it was Tk
  2,000) [12].
- **This is not for commercial goods,** whatever they cost [13]. Customs decides what counts as commercial.
- Express clearance ends at **30 kg**. A heavier parcel goes the long way, with an agent. So do goods that the import
  policy controls [14].

DHL's fees from 1 January 2027: $14 or 2 % of the tax for paying it for you, whichever is more; $12 for clearing; $25 if
customs opens the parcel; $6 a line for more than five kinds of goods; $50 when a permit must be filed [2].

## Papers

| You | Need |
|---|---|
| A private person who gets a gift or a parcel under Tk 4,000 | copy of the national ID or passport [14] |
| A company or lab that gets a sample or a gift | its VAT number, or a number that the customs station gives it (CIN) [14] |
| A company that imports in its own name | import licence (IRC), VAT number (BIN), tax return, bank account [3][11] |
| Anyone who imports in the way of business | VAT registration from the first taka, whatever the turnover [3] |

The licence comes in classes by the yearly value: up to Tk 5 lakh for Tk 5,000, up to Tk 25 lakh for Tk 10,000, each
with 15 % VAT on top. It needs a trade licence, tax and VAT numbers, a bank's letter and membership of a chamber or
association [11].

### Radio: Wi-Fi and Bluetooth

The regulator, BTRC, wants an enlistment for importers of radio equipment, valid two years, and a permit for each
shipment before it arrives. Its list names "all kinds of IoT equipment" and equipment at 2.4 GHz [15]. In 2018 devices
of up to 2 W were let off the Tk 25,000 fee and the approval, for a Tk 5,000 application [16]. **We found no proof that
this exemption still stands.** An ESP32 sends with about 0.1 W. Shops sell such boards openly, but a product with your
name on the box is another matter: ask BTRC before you order a hundred.

### Batteries

Lithium batteries sent alone fly only on cargo aircraft. Beside or inside the device they may go by passenger aircraft,
up to 5 kg a package. Alone or beside the device they must be charged to 30 % or less, and the maker must have a test
summary (UN 38.3) [17]. Many couriers refuse loose cells. **Buy them here, or order them inside or beside the device.**

### Drones

For drones the tax is the smallest question. Read on 2026-12-28, the rules and the policy in the original Bangla. **This is a builder's reading and no legal advice: ask the aviation authority, CAAB, in writing before you import or fly one.**

| Text | State | What it says |
|---|---|---|
| **Civil Aviation Rules 2026** (S.R.O. 377-Law/2026) [20] | gazette of 2026-10-19, in force 21 days later | A drone is an aircraft (rule 2). **No pilotless aircraft that can fly may be flown without the written approval of the authority's chairman** (rule 70). Aircraft and their parts are imported only on the conditions that the authorities set (rule 95). We found no exception for a low weight, a toy or a flight indoors |
| Drone Registration and Flying Policy 2020 [21] | gazette of 2020-10-05, still published by the ministry and by BTRC | Classes by use. Recreation needs no permit in a green zone, by day and below 100 ft; densely populated places are not green. It needs registration only if the drone can fly above 100 ft or weighs more than 5 kg. **Education and research always need registration and permission.** Drones, and parts of drones, over 5 kg need a no-objection from the Ministry of Defence |
| Import Policy Order 2026-2029 [22] | gazette of 2026-08-24 | Drones and drone parts may be imported in accordance with that policy (read in an unofficial translation) |
| Drafts of 2021 and 2024 [23] | drafts only | The limits of 248 and 250 g that shops and forums name stand only here |

- **The two texts pull apart.** The policy lets a hobby pilot fly in a green zone without asking. The rules stand higher and ask for written approval for everything without a pilot. **That is no new demand:** the rules of 1984, in force when the policy was made, said the same in their rule 118 [25], and in 2014 the authority asked for its permission even for toy planes [26]. We found no text that joins rules and policy. Only the authority can say which one it follows.
- **What is clearly no flight:** a simulator, motors without propellers, and a drone that is fixed to a stand.
- **Bans for a time:** all civil drones were stopped from 10 to 15 February 2026, for the election [24]. Look at the [authority's site](https://caab.gov.bd/) first.
- **Motors, propellers and boards alone** are ordinary electrical goods in the tariff. Do not declare a drone as something else.

## Paying

- **A personal card** pays at most $300 for one online purchase of goods [18]. Split an order only where each part is a
  real order of its own.
- **A company** may import on a purchase contract, without a letter of credit and without a limit on the value, since
  August 2026 [19]. A bank transfer to a JLCPCB balance is possible too.

## Worked example

Five assembled boards for $150, sent by DHL for $38, code 8543.70.90 (computed):

| Line | Amount |
|---|---|
| Value with freight | $188 |
| Tax, 39.75 % | $74.73 |
| DHL for paying it | $14 |
| **Landed** | **$276.73, or $55 a board** |
| Lost for a company with a VAT number | $18.80 of the tax, and the fee |

If customs decides that it is a radio device (64.25 %), the tax becomes $120.79. Plan with that number too.

## When the answer changes

- **Every June** the budget changes the rates. Look the code up again: the calculator takes a minute.
- **You sell a product in quantity:** compare a finished product with parts that you assemble here.
  [The desk pet's price](cost-and-price-a-desk-pet-in-bangladesh.md) shows how.
- **You could make the board smaller or simpler:** [what an order really costs](make-or-buy-a-controller-board.md).

## Sources

1. [Bangladesh Customs: duty calculator](https://bangladeshcustoms.gov.bd/trade_info/duty_calculator), accessed 2026-12-24
2. [DHL Express Bangladesh: customs services, prices from 2027-01-01](https://mydhl.express.dhl/bd/en/ship/customs-services.html), accessed 2026-12-24
3. [PwC: Bangladesh, other taxes, with import duties and what can be set off](https://taxsummaries.pwc.com/bangladesh/corporate/other-taxes), accessed 2026-12-24
4. [Bangladesh Customs: operative tariff, each tax for each code](https://bangladeshcustoms.gov.bd/trade_info/operating_center), accessed 2026-12-24
5. [Bangladesh Customs: database of advance rulings](https://bangladeshcustoms.gov.bd/trade_info/advance_rulling_database), accessed 2026-12-24
6. [Customs ruling 46/2024, "Industrial Robot (AGV)", 2024-11-10](https://bangladeshcustoms.gov.bd/advance_ruling/46.Paxar_Bangladesh_.pdf), accessed 2026-12-24
7. [Customs ruling 19/2024, "Wi-Fi/Modem/Lan Card", 2024-07-29](https://bangladeshcustoms.gov.bd/advance_ruling/19-24_Welcome_Trading.pdf), accessed 2026-12-24
8. [JLCPCB: quote page, shipping to Bangladesh](https://cart.jlcpcb.com/quote), accessed 2026-12-14
9. [DE International: shipping from China by the kilogram](https://decl.bd/blog/china-to-bangladesh-shipping-cost-per-kg), accessed 2026-12-24
10. [Total Import Solution: air cargo rates 2026](https://totalimportsolution.com/china-to-bangladesh-air-cargo-rate-2026/), accessed 2026-12-24
11. [BD Advocacy: import registration certificate, fees and papers](https://bdadvocacy.com/guides/irc-erc-import-export-registration/), accessed 2026-12-24
12. [NBR order SRO 228-Ain/2025/50/Customs, 2025-05-29](https://nbr.gov.bd/uploads/sros/39.SRO-297-2019-D-minimis-Rules-Amend_.pdf), accessed 2026-12-24
13. [The Financial Express: rule for samples and low-value goods (2019)](https://thefinancialexpress.com.bd/trade/commercial-samples-import-made-tax-free-1569729172), accessed 2026-12-24
14. [NBR order SRO 207-Ain/2024/59/Customs, express shipments, rules 12 and 13](https://nbr.gov.bd/uploads/sros/46._SRO-207-Ain-2024-59-Customs_Expedited-Shipment-Rules-New_.pdf), accessed 2026-12-24
15. [Nemko: BTRC's rules for radio equipment (2025)](https://www.nemko.com/blog/updates-on-regulations-for-telecom-equipment-in-bangladesh), accessed 2026-12-24
16. [The Daily Star: IoT devices need approval (2018)](https://www.thedailystar.net/node/1567369), accessed 2026-12-24
17. [IATA: fact sheet on lithium batteries](https://www.iata.org/en/iata-repository/pressroom/fact-sheets/fact-sheet-lithium-batteries), accessed 2026-12-24
18. [The Daily Star: the $300 card limit (2026-12-07)](https://www.thedailystar.net/business/news/300-card-limit-applies-only-general-online-purchases-bangladesh-bank-4354996), accessed 2026-12-24
19. [Dhaka Tribune: imports without a letter of credit (2026-08-25)](https://www.dhakatribune.com/business/418305/imports-allowed-outside-lcs-without-value-limits), accessed 2026-12-24
20. [Ministry of Civil Aviation and Tourism: Civil Aviation Rules 2026, gazette, in Bangla](https://mocat.gov.bd/pages/notices/%E0%A6%AC%E0%A7%87%E0%A6%B8%E0%A6%BE%E0%A6%AE%E0%A6%B0%E0%A6%BF%E0%A6%95-%E0%A6%AC%E0%A6%BF%E0%A6%AE%E0%A6%BE%E0%A6%A8-%E0%A6%9A%E0%A6%B2%E0%A6%BE%E0%A6%9A%E0%A6%B2-%E0%A6%AC%E0%A6%BF%E0%A6%A7%E0%A6%BF%E0%A6%AE%E0%A6%BE%E0%A6%B2%E0%A6%BE-%E0%A7%A8%E0%A7%A6%E0%A7%A8%E0%A7%AC-c87j6l-6ad99223e0cf9948293291c4), accessed 2026-12-28
21. [BTRC: Drone Registration and Flying Policy 2020, gazette, in Bangla](https://btrc.gov.bd/pages/policies/drone-registration-and-flight-policy-2020-uom3v6-6a7b55876ab58a374345835c), accessed 2026-12-28
22. [Trace Consulting: Import Policy Order 2026-2029, unofficial translation](https://traceconsultingltd.com/storage/958/IPO-2026-29-(English)---Unofficial-Translation.pdf), accessed 2026-12-28
23. CAAB: [draft order of 2021](https://new.caab.gov.bd/corporate/drone.pdf), and The Daily Star: [regulations in draft, 2024](https://www.thedailystar.net/tech-startup/news/new-drone-regulations-draft-licence-and-clearance-be-mandatory-3751206), accessed 2026-12-28
24. [Bangla Tribune: drones stopped for the election, 2026](https://www.banglatribune.com/others/933282/), accessed 2026-12-28
25. [CAAB: Civil Aviation Rules 1984, part VI, rule 118](http://ops.caab.gov.bd/file-manager/p6.pdf), copy of 2009, accessed 2026-12-28
26. The Daily Star: [the authority on drones without permission, 30 December 2014](https://www.thedailystar.net/no-drone-allowed-in-countrys-airspace-57769), accessed 2026-12-28
