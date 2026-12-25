---
type: guide
name: What a robot must meet before it is sold
summary: "For a small maker who sells a robot or a kit in the EU, with a short part on the USA and Great Britain: which law fits, from which date, what a kit and open files change, and the path from the risk assessment to the CE mark, with article numbers."
tags: [safety, power-design]
keywords: [lithium-battery, ce-mark, ce-marking, machinery-regulation, 2023/1230, 2006/42/EC, radio-equipment-directive, emc, rohs, weee, battery-regulation, gpsr, cyber-resilience-act, ai-act, product-liability, toy-safety, iso-10218, iso-13482, iso-13849, iso-12100, un38.3, fcc, osha, ul-3300, ukca, declaration-of-conformity, technical-file, certification, regulation, law, compliance, sell-a-robot, notified-body]
question: Which laws and standards must my robot meet before I may sell it, and in which order do I work through them?
options: []
recommendation: "In the EU a robot that is no toy is nearly always a machine: do a risk assessment by ISO 12100, design and test to it, keep a technical file, sign one declaration that names every law that applies, then put the CE mark on. Most robots need no outside body; a robot whose safety function learns by itself does. From 20 January 2027 the Machinery Regulation (EU) 2023/1230 takes the place of the old directive."
evidence: researched
last_verified: 2026-12-25
---

# What a robot must meet before it is sold

> **Danger: this is no legal advice.** We read the laws and wrote down where to look; we are no lawyers, and nobody tested a product by this page. A mistake here can hurt somebody or stop your sales. Before you sell, ask the
> market surveillance authority or product contact point of your country, a test house, or a lawyer for product law. For a machine with a dangerous arm, drive or weight, let a qualified person lead the risk assessment.

For somebody who built a robot or a kit and wants to sell a few of them. Every date was read in the law on 2026-12-25, with later acts and corrections up to that day.

## Short answer

1. **Is it made for children under 14 to play with?** Then the toy law fits. If not, a robot is nearly always **machinery** [1].
2. **Has it Wi-Fi, Bluetooth or another radio?** Then the radio law fits too, with its rules on cybersecurity [5][6].
3. **Then nearly always:** RoHS on substances, WEEE on waste, the Battery Regulation, and from December 2027 the Cyber Resilience Act.
4. **One file, one declaration, one CE mark** for all of them together (Art. 21(3)) [1].
5. **Most robots need no outside body.** You check, sign and answer for it yourself (module A, Art. 25(4)) [1]. The exceptions are [below](#when-an-outside-body-is-needed).

## The dates that matter now

| From | What | Where it stands |
|---|---|---|
| already | Report a hole in your software that is being used by attackers: a first warning within 24 hours, more within 72 | Cyber Resilience Act, Art. 14 and 71(2), since 11 September 2026. Also for products sold earlier, Art. 69(3) [12] |
| already | A maker is liable for software too, and for files from which things are made | Directive (EU) 2024/2853, Art. 2(1) and 4(1): products sold after 9 December 2026 [15]. It is a directive, so each country's own law puts it into force: ask whether yours has done so |
| **20 January 2027** | **The Machinery Regulation replaces Directive 2006/42/EC.** The first print said 14 January; a correction changed it | Regulation (EU) 2023/1230, Art. 51 and 54 [1], corrected on 4 July 2023 [2] |
| 18 February 2027 | A user must be able to take out and replace a battery of up to 5 kg; each battery has a QR code; one over 2 kWh for industry has a passport | Battery Regulation, Art. 11, 13(6), 77 and 96 [10] |
| 11 December 2027 | The Cyber Resilience Act applies in full. On the same day the cybersecurity rules under the radio law end | Art. 71(2) [12]; Regulation (EU) 2026/339 [7] |
| 2 August 2028 | Rules for AI that carries a safety function | [AI Act](#the-other-laws-in-one-table) as changed in July 2026 [13][14] |
| 1 August 2030 | The new Toy Regulation replaces Directive 2009/48/EC | Regulation (EU) 2025/2509, Art. 56 and 59 [4] |

**No delay of the Machinery Regulation was found.** The EU's own database of laws lists two acts that change it, of 2024 on emergencies and of July 2026 on AI, and neither moves the date [14]. New proposals of May 2025 and December 2026 would change parts of it;
they are proposals only [16]. **A robot that was sold before 20 January 2027** under the old directive may stay on the market (Art. 52) [1].

## Machine or toy?

| Your robot | Law | Article |
|---|---|---|
| Linked parts, at least one moves, driven by something other than muscle, joined for a specific application | Machinery | 2023/1230, Art. 3(1)(a) [1] |
| The same, but only the software for its task is still to be loaded | Machinery too | Art. 3(1)(f) |
| An arm without gripper or task, to be built into something larger | Our reading: usually **partly completed machinery**. It gets a declaration of incorporation and assembly instructions, and no CE mark under this law | Art. 3(10), 11 and 22 |
| Designed or intended for play by children under 14, even if adults like it too | Toy: today Directive 2009/48/EC [3], from 1 August 2030 Regulation (EU) 2025/2509 [4] | Art. 2(1) of both |
| For lessons in school under an adult instructor | Not a toy | Annex I, point 13 of the directive; Part II, point 13 of the new regulation |
| An appliance for the home, such as a cleaning robot | Not machinery, **if** the low-voltage or the radio law covers it. Then that law asks for its safety | Art. 2(2)(p)(i) |
| Built for research and used for a time in a laboratory | Not machinery. Selling it as a product for everybody is another matter | Art. 2(2)(m) |

**Writing "not a toy" on the box is not enough.** What counts is what a parent can reasonably assume from its functions, size and looks (Art. 2(1)) [4].

## Kits, open files and changed robots

- **A complete kit:** the law has no exception for kits of robots. Our reading: whoever sells all the parts for one certain robot sells that machine, and must do the work for the robot as it stands when the instructions were followed. Ask your authority.
- **Boards for developers** are free from the radio and EMC laws only when they are custom-built for professionals and used only in research and development: Annex I of [5], Art. 2(2)(e) of [8]. A kit for hobby builders is not that.
- **Open files alone:** the machinery law speaks of supplying a product in the course of business, paid or free (Art. 3(11)) [1]. Our reading: publishing drawings is not that. Whoever builds from them and sells is the maker and has all the duties (Art. 3(18)) [1].
- **But liability knows files:** "product" there includes software and digital files for making things. Free and open-source software outside business is left out (Art. 2(2) and 4(1)) [15].
- **Open-source software** falls under the Cyber Resilience Act only when it is supplied in the course of business (recital 18) [12]. Software in the robot that you sell is part of your product, whoever wrote it, and you must check it (Art. 13(5)) [12].
- **Building for your own firm counts too:** who makes a machine and puts it into service for own use is its maker (Art. 3(18)(b)) [1].
- **Changing a robot that somebody else sold** so that a new hazard arises can make you its maker. A private person who does it for own use is left out (Art. 3(16) and 18) [1].

## The path

1. **Write down what it is and which laws fit:** what it is for, who uses it, where, who may be near it, and how people will misuse it. Go through the [table of laws](#the-other-laws-in-one-table).
2. **Assess the risks,** before the design is finished. The law asks for it (Annex III, Part B) [1] and ISO 12100 gives the method. Bring masses, speeds, forces and stopping distances: [what to bring](../../skills/arch-safety/references/standards.md#risk-assessment-what-the-builder-brings).
3. **Design the hazard away, then guard it, then warn of it,** in this order. For the electric part: [power and emergency stop](size-the-power-and-the-emergency-stop.md); for the layers of a stop: [the skill on safety](../../skills/arch-safety/SKILL.md).
4. **Look at what is new for robots** in Annex III of the regulation [1]:
   - a connected device or a changed program must not make it dangerous, and it keeps a trace of changes to its safety software (1.1.9, 1.2.1);
   - a lost radio link must not lead to danger (1.2.1); an emergency stop always works and is no substitute for other protection (1.2.4.3);
   - people share its space: contact, and stress too (1.3.7); a robot that drives by itself has a way to be watched and stopped from afar where that matters (3.2.4);
   - one that learns stays within its task and its space (1.2.1).
5. **Choose standards.** They are not a duty. But one that is listed in the Official Journal gives you the presumption that you meet the points it covers (Art. 20(1)) [1]. See [the standards](#the-standards).
6. **Test, and keep the reports:** safety functions by breaking them on purpose, stability, heat, the electric part, radio and EMC. A radio module that has its own CE mark does not settle the robot: the whole product must meet the law (Art. 10 and 17(1)) [5].
7. **Make the technical file:** description, risk assessment, drawings, circuit diagrams, list of standards, test reports, instructions, and how you keep each piece the same. For a robot that works by sensors, also what its system can and cannot do. Keep it for 10 years (Annex IV and Art. 10(3)) [1].
8. **Write the instructions** in the language of the country. They may be digital, but who sells to private people adds the safety information on paper (Art. 10(7)) [1].
9. **Sign the EU declaration of conformity,** one for all laws (Art. 21 and Annex V) [1].
10. **Mark the robot:** CE, name, postal and digital address, type, year and serial number (Art. 10(5), 10(6) and 24) [1], and the crossed-out bin [11].
11. **Register** as a producer of devices and of batteries in each member state where you sell: Art. 55 of [10], Art. 16 of [11].
12. **After the sale:** keep a list of complaints, repair or recall what is dangerous, report accidents and holes in the software, and deliver security updates.

**Not based in the EU?** Then a firm in the EU must answer for the product: the importer, an authorised representative, or the firm that stores and ships it. Its address stands on the product or its papers: Art. 4 of [17] and, for consumer products, Art. 16 of [9].

### When an outside body is needed

| Case | Law |
|---|---|
| A safety function that **learns or changes by itself through machine learning**, sold alone or built in. For the machine, only that system | 2023/1230, Annex I, Part A, points 5 and 6, with Art. 25(2) [1] |
| Safety parts sold alone, such as a scanner that detects people or a logic unit, and no fitting listed standard covers it all | Annex I, Part B, points 15 and 17, with Art. 25(3) |
| Radio rules on spectrum or cybersecurity where you did not fully follow a listed standard | 2014/53/EU, Art. 17(4) [5] |
| A toy for which you did not fully follow the listed standards | 2009/48/EC, Art. 19(3) [3] |
| From 11 December 2027: a voice assistant for the home, or a connected toy that talks or films, when you did not fully follow a listed standard for its cybersecurity | 2024/2847, Art. 32(2) and Annex III, class I, points 16 and 18 [12] |

A learned policy that only decides how to grasp is not in the first row by itself. It gets there when it also carries the safety, for example when it is what keeps the arm from hitting a person. **So keep safety out of the learned part.**

## The other laws, in one table

| Law | What it asks of a robot | Since or from | Mind |
|---|---|---|---|
| **Radio** 2014/53/EU [5] | Safety without a lower limit of voltage, EMC, good use of the spectrum. Takes the place of the EMC and the low-voltage directive for radio equipment (Art. 1(4), 3) | in force | The papers name the bands and the highest power (Art. 10(8)) |
| **Radio: cybersecurity**, Regulation (EU) 2022/30 [6] | A device that reaches the internet, even through another one, does no harm to the network; one that handles personal data protects them | 1 August 2025 to 10 December 2027 [6][7] | EN 18031 gives no presumption if the user may do without a password [18] |
| **EMC** 2014/30/EU [8] | Disturbs nothing and is not disturbed. For a robot without a radio | in force | Test early, with the motors under load |
| **Low voltage** 2014/35/EU [19] | Electric safety from 50 V alternating or 75 V direct current, without a radio | in force | A robot at 12 to 48 V is below it, its mains charger is not |
| **RoHS** 2011/65/EU [20] | Ten substances under a limit, such as 0.1 % lead, in each material | in force | Ask each supplier for a statement. Not for mobile machines that only professionals can buy (Art. 2(4)(g)) |
| **WEEE** 2012/19/EU [11] | Register, mark with the bin, pay for the waste | in force | National law, in each country anew. A proposal of 15 December 2026 would replace it [16] |
| **Batteries** (EU) 2023/1542 [10] | See [below](#batteries) | in steps | |
| **General product safety** (EU) 2023/988 [9] | For products for consumers, what no other law covers; online offers show maker, address, picture and warnings (Art. 2, 19) | 13 December 2024 | Report an accident without delay (Art. 20) |
| **Cyber Resilience Act** (EU) 2024/2847 [12] | A risk assessment for security, updates for at least five years or the shorter time of expected use, a list of the software parts, a contact for reports (Art. 13, Annex I) | 11 December 2027; reports since 11 September 2026 | Voice assistants for the home and toys that talk or film are "important products" (Annex III) |
| **AI Act** (EU) 2024/1689, changed by (EU) 2026/1744 [13][14] | A robot that talks with people must let them know that it is an AI, unless that is plain (Art. 50(1)) | 2 August 2026 | Since July 2026 machines stand in Section B of its Annex I: its rules for risky AI will come through the machinery law, by 2 August 2028. For toys and radio equipment they apply directly, from the same day |

### Batteries

| Rule | Date | Article [10] |
|---|---|---|
| Up to 5 kg is **portable**, unless made for industry; above it is **industrial**, as long as it does not drive a vehicle | | 3(1)(9) and (13) |
| Who builds a pack is its maker: conformity assessment, declaration and CE mark for the battery | since 18 August 2024 | 17, 38, 96(2)(b) |
| Bin symbol on each battery | since 18 August 2025 | 13(4) |
| Register as producer in each member state, also when the battery is inside the robot | since 18 August 2025 | 55, 96(2)(c) |
| The user can take a portable battery out with common tools and put in another one; spare batteries for five years after the last robot of the model; no software lock | 18 February 2027 | 11 |
| QR code; for industrial ones above 2 kWh a battery passport | 18 February 2027 | 13(6), 77 |

- **Exceptions to "the user can take it out"** were widened in July 2026, for example for toys until 31 July 2030, and only where safety needs them [21].
- **The label with capacity** waits for an act that sets its form; we found none in the EU's database on 2026-12-25.
- **Shipping: UN 38.3.** Each type of lithium battery must have passed the tests of section 38.3 of the UN Manual of Tests and Criteria. A pack that you build from tested cells needs its own test, and its maker hands out a test summary. We read this in the
  US rules [22], because the UN's own site refused our script; in the EU, Directive 2008/68/EC binds transport by road and rail to the UN's agreements [23]. Buy a pack that has its summary.

## The standards

ISO's own catalogue refused our script on 2026-12-25. What stands here comes from the EU's lists of harmonised standards and from the DIN institute.

| Standard | For | State on 2026-12-25 |
|---|---|---|
| ISO 12100:2010 | the method of the risk assessment, for every machine | on both lists, old and new law [31][32] |
| ISO 13849-1:2023 | how reliable a safety function must be | on both. Under the new law not for controls that learn, nor for driving by itself [32] |
| ISO 10218-1:2025 and -2:2025 | industrial arm; the application and cell round it, people beside it included | on the list of the old directive since September 2026 [31], and on the new one. The editions of 2011 lose their place there on 7 September 2028 [32] |
| ISO 13482:2014 | care robots; the new edition is for service robots in general | on both lists. The new edition stood as a final draft of September 2026 at DIN [24] |
| ISO 3691-4:2023 | driverless trucks and transport robots in industry | on the new list, with many points left out [32] |
| EN 50742:2026 | protection against corruption of data and programs | on the new list [32]; this is the part that the others leave open |

**The new list:** the Commission adopted about 800 standards for the Machinery Regulation on 16 December 2026 and prints them in the Official Journal on 31 December 2026; we read the preliminary list [32]. The list for the old directive ends on 20 January 2027 [31].
**Read the restrictions:** neither ISO 10218 nor ISO 13482 covers protection against corruption (1.1.9) or controls that learn (1.2.1). You must meet these points in another way. More on each standard: [the skill on safety](../../skills/arch-safety/references/standards.md).

## The USA and Great Britain

There is no CE mark in the USA and no single law for robots.

| Topic | Rule |
|---|---|
| Radio | A device that sends must be **certified** before it is sold: 47 CFR 15.201(b) [25]. A certified module saves most of it; then the robot says "Contains FCC ID: ..." (15.212) |
| Other electronics | Supplier's Declaration of Conformity, a test and a declaration by yourself: 15.101. A device used only as a control in an industrial plant is largely exempt: 15.103(b) |
| Home-built | No permission for up to five pieces for personal use, **if they are not sold and not made from a kit**: 15.23. So who sells a kit cannot lean on it |
| At work | OSHA has no standard of its own for robots [26]. The employer must guard dangerous points: 29 CFR 1910.212 [25] |
| Children | Toys meet ASTM F963-23 (16 CFR 1250.2), and an accepted test house tests children's products again and again (16 CFR 1107.21) [25] |
| Voluntary | UL 3300 for service, education and entertainment robots near consumers, revised on 14 August 2026 [27]. A shop, insurer or customer may ask for it |
| Lithium batteries | UN 38.3 as above: 49 CFR 173.185 [22] |

**Great Britain** takes the CE mark for many product groups, machinery and toys among them, beside its own UKCA mark; read the conditions for your product [28]. Northern Ireland follows its own rules. **Elsewhere** ask first who gives permission for radio devices, and what the carrier wants to see for lithium batteries.
 For one country in detail, see [Import electronics into Bangladesh](import-electronics-into-bangladesh.md).

## Who to ask

- The **market surveillance authority** for machinery in your country: the Commission's page on machinery has lists by country and by sector [29].
- The **Commission's guide** to the new regulation is not finished. Parts of it, among them the one on cybersecurity, came out in November 2026; the rest is announced for 2027 [29].
- **For the software part:** the Commission's guidance on the Cyber Resilience Act of 17 November 2026, which has an industrial robot and a robot vacuum cleaner among its examples [30].

## What we could not read

EUR-Lex, ISO's catalogue, the UN's page on its test manual, the FCC's and PHMSA's own pages refused a script. The laws were read in the EU Publications Office's service for programs, the US rules in the official eCFR. We read the articles named here, not every page of each law, and no standard's text, because standards are sold.

## Sources

1. [Regulation (EU) 2023/1230 on machinery](https://publications.europa.eu/resource/celex/32023R1230), as printed on 29 June 2023, accessed 2026-12-25
2. [Corrigendum of 4 July 2023 to Regulation (EU) 2023/1230](https://publications.europa.eu/resource/celex/32023R1230R%2801%29), 20 January 2027 in place of 14 January, accessed 2026-12-25
3. [Directive 2009/48/EC on the safety of toys](https://publications.europa.eu/resource/celex/32009L0048), accessed 2026-12-25
4. [Regulation (EU) 2025/2509 on the safety of toys](https://publications.europa.eu/resource/celex/32025R2509), accessed 2026-12-25
5. [Directive 2014/53/EU on radio equipment](https://publications.europa.eu/resource/celex/32014L0053), accessed 2026-12-25
6. [Delegated Regulation (EU) 2022/30](https://publications.europa.eu/resource/celex/32022R0030), with the new date of [Delegated Regulation (EU) 2023/2444](https://publications.europa.eu/resource/celex/32023R2444), accessed 2026-12-25
7. [Delegated Regulation (EU) 2026/339](https://publications.europa.eu/resource/celex/32026R0339), which ends 2022/30 on 11 December 2027, accessed 2026-12-25
8. [Directive 2014/30/EU on electromagnetic compatibility](https://publications.europa.eu/resource/celex/32014L0030), accessed 2026-12-25
9. [Regulation (EU) 2023/988 on general product safety](https://publications.europa.eu/resource/celex/32023R0988), accessed 2026-12-25
10. [Regulation (EU) 2023/1542 on batteries](https://publications.europa.eu/resource/celex/32023R1542), accessed 2026-12-25
11. [Directive 2012/19/EU on waste electrical and electronic equipment](https://publications.europa.eu/resource/celex/32012L0019), accessed 2026-12-25
12. [Regulation (EU) 2024/2847, Cyber Resilience Act](https://publications.europa.eu/resource/celex/32024R2847), accessed 2026-12-25
13. [Regulation (EU) 2024/1689, AI Act](https://publications.europa.eu/resource/celex/32024R1689), accessed 2026-12-25
14. [Regulation (EU) 2026/1744](https://publications.europa.eu/resource/celex/32026R1744), which changes the AI Act and the Machinery Regulation, in force since 27 July 2026, accessed 2026-12-25
15. [Directive (EU) 2024/2853 on liability for defective products](https://publications.europa.eu/resource/celex/32024L2853), accessed 2026-12-25
16. [Proposal COM(2026) 1184 on product compliance and market surveillance](https://publications.europa.eu/resource/celex/52026PC1184), 10 December 2026, and [COM(2026) 1163 on electrical waste](https://publications.europa.eu/resource/celex/52026PC1163), 15 December 2026; and [COM(2025) 504](https://publications.europa.eu/resource/celex/52025PC0504) of May 2025 on digital papers. Only title, date and the acts that they would change were read, accessed 2026-12-25
17. [Regulation (EU) 2019/1020 on market surveillance](https://publications.europa.eu/resource/celex/32019R1020), accessed 2026-12-25
18. [Decision (EU) 2022/2191, harmonised standards for radio equipment](https://publications.europa.eu/resource/celex/02022D2191-20261115), as it stood on 15 November 2026, entries 164 to 166, accessed 2026-12-25
19. [Directive 2014/35/EU on electrical equipment within voltage limits](https://publications.europa.eu/resource/celex/32014L0035), accessed 2026-12-25
20. [Directive 2011/65/EU, RoHS](https://publications.europa.eu/resource/celex/32011L0065), with four more substances by [Directive (EU) 2015/863](https://publications.europa.eu/resource/celex/32015L0863), accessed 2026-12-25
21. [Delegated Regulation (EU) 2026/1770 on removable batteries](https://publications.europa.eu/resource/celex/32026R1770), accessed 2026-12-25
22. [49 CFR 173.185, lithium cells and batteries](https://www.ecfr.gov/current/title-49/section-173.185), as of 22 December 2026, accessed 2026-12-25
23. [Directive 2008/68/EC on the inland transport of dangerous goods](https://publications.europa.eu/resource/celex/32008L0068), accessed 2026-12-25
24. [DIN's page on the project ISO 13482](https://www.din.de/en/wdc-proj:din21:343936858), accessed 2026-12-25
25. eCFR as of 22 December 2026: [47 CFR part 15](https://www.ecfr.gov/current/title-47/part-15), [29 CFR 1910.212](https://www.ecfr.gov/current/title-29/section-1910.212), [16 CFR 1250.2](https://www.ecfr.gov/current/title-16/section-1250.2) and [16 CFR 1107.21](https://www.ecfr.gov/current/title-16/section-1107.21), accessed 2026-12-25
26. [OSHA on robotics](https://www.osha.gov/robotics), accessed 2026-12-25
27. [UL 3300, page of its publisher](https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3300), accessed 2026-12-25
28. [Product marking by sector in Great Britain and Northern Ireland](https://www.gov.uk/government/publications/product-regulations-by-sector-and-current-approaches-to-product-marking-ukca-and-ce-regimes/product-regulations-by-sector-and-current-approaches-to-product-marking-ukca-and-ce-regimes) and the [guide for Great Britain](https://www.gov.uk/guidance/placing-ukca-or-ce-marked-products-on-the-market-in-great-britain), gov.uk, accessed 2026-12-25
29. [European Commission: Machinery](https://single-market-economy.ec.europa.eu/sectors/mechanical-engineering/machinery_en), accessed 2026-12-25
30. [Commission guidance on the Cyber Resilience Act](https://publications.europa.eu/resource/celex/52026XC06013), 17 November 2026, accessed 2026-12-25
31. [Decision (EU) 2026/2015](https://publications.europa.eu/resource/celex/32026D2015) and the [list for Directive 2006/42/EC](https://publications.europa.eu/resource/celex/02023D1586-20260907) that it changes and ends, accessed 2026-12-25
32. [European Commission: harmonised standards for the Machinery Regulation](https://single-market-economy.ec.europa.eu/single-market/goods/european-standards/harmonised-standards/machinery-mr_en), with the preliminary full list as a PDF, accessed 2026-12-25
