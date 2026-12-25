---
type: guide
name: Choose a licence for an open robot
summary: What you may do with somebody else's robot, board or model, and which licence to give your own - permissive, share-alike, CERN's hardware licences, Creative Commons, non-commercial and no licence at all - with a count over the 103 robots of this wiki, the desk robots and ESP32 boards you may sell copies of, and how to lay out an open hardware repository.
tags: [non-commercial]
keywords: [licence, license, open-hardware, open-source, cern-ohl, apache-2.0, mit, gpl, creative-commons, cc-by-nc, oshwa, trademark, commercial-use, repository, desktop-pet, esp32]
question: May I build, change and sell a robot from somebody else's files, and which licence should my own robot have?
options: [Apache-2.0, MIT, CERN-OHL-P-2.0, CERN-OHL-W-2.0, CERN-OHL-S-2.0, GPL-3.0, CC-BY-4.0, CC-BY-SA-4.0, "CC-BY-NC", "no licence"]
recommendation: "To use a design in a product, take only parts under Apache-2.0, MIT, BSD, CERN-OHL-P or CC BY, or be ready to publish your changes under GPL, CERN-OHL-S or CC BY-SA; leave out anything marked NC or without a licence, or ask its owner. For your own robot: CERN-OHL-S for the hardware if copies must stay open, CERN-OHL-P or Apache-2.0 if everybody may do anything, Apache-2.0 or MIT for the software, CC BY for the pages, and your name and logo kept out."
evidence: researched
last_verified: 2026-12-24
---

# Choose a licence for an open robot

For builders who start from somebody else's robot, or who publish their own. It says what the common licences ask in
plain words. What the law asks of the robot itself stands in [What a robot must meet before it is sold](what-a-robot-must-meet-before-it-is-sold.md). It is not legal advice: before you sell, let somebody who knows the law read the licence texts themselves.

## Short answer

- **No licence means no permission.** Files on the internet without a licence stay their owner's. You may look, not copy
  [1]. Ask for one: most owners only forgot.
- **"NC" means not for a product.** Anything marked non-commercial is out if the use is meant to earn money [2], however
  open the project looks.
- **For a product, look for** Apache-2.0, MIT, BSD, CERN-OHL-P or CC BY: keep the notice and go. GPL, CERN-OHL-S and CC
  BY-SA also allow selling, but your changes must be open too.
- **For your own robot:** one licence for the hardware, one for the software, one for the texts, each named in its
  folder. Your name and logo stay yours.

## What decides it

- **Will anybody earn money with it?** That includes you, later.
- **Must copies stay open?** Then choose a licence that says so. A permissive one lets a factory close your design and
  sell it.
- **What is it?** Software, circuit and mechanical files, pictures and texts are different kinds of work. Creative
  Commons itself advises against its licences for software and hardware [2].

## Options compared

| Licence | Cost | Strengths | Limits | Best when |
|---|---|---|---|---|
| Apache-2.0, MIT, BSD | keep the notice; Apache also asks you to mark changed files | sell, change, close it; Apache adds a patent licence | copies may be closed | software; hardware you want everywhere |
| CERN-OHL-P-2.0 | keep the notice | the same, in words made for hardware | copies may be closed | open hardware for industry |
| CERN-OHL-W-2.0 | publish changes to the design itself | may sit inside a larger closed machine | read the text for what counts as part of it | a module or a part |
| CERN-OHL-S-2.0 | publish the complete source of what you sell [3] | copies stay open; made for things, not only files | a closed product cannot contain it, apart from parts anybody can buy | a robot that must stay open |
| GPL-3.0 | publish your source with the product | the strongest known text for software | written for software; what it means for a circuit board is argued about | firmware that must stay open |
| CC BY 4.0, CC BY-SA 4.0 | name the author; SA: same licence for changes | known to everybody | not for software or hardware, by its makers' own advice [2] | texts, pictures, films |
| CC BY-NC and its kin | no commercial use | the author keeps the business | not open hardware by the common definition [4]; what is "commercial" is unclear at the edges | art, some courses |
| None | nothing is allowed [1] | none | nobody can build on it safely | never on purpose |

## What the open robots do

Counted on 2026-12-24 over the 103 robots of [this wiki's Atlas](../robots/README.md). 62 of them publish hardware
files, all or in part:

| Hardware licence | Robots | You may sell a robot made from it |
|---|---|---|
| Notice only: Apache-2.0, MIT, BSD, CERN-OHL-P | 24 | yes, with the notice |
| Share alike: CC BY-SA, CERN-OHL-S and -W, GPL | 8 | yes, and your changes are open too |
| Non-commercial | 11 | no |
| None that we could find | 19 | not without asking |

So **nearly half of the "open" robots may not go into a product as they are.** Six of those eleven are complete in every
other way, and [LEAP Hand](../robots/leap-hand.md) shows a common trap: its hardware may be sold, its software may not.
Each robot's page names its licences.

### Talking gadgets and ESP32 boards

| Design | Licence | In a product? |
|---|---|---|
| [xiaozhi-esp32](../software/firmware/xiaozhi-esp32.md) firmware | MIT | yes; not its fonts, which have no licence |
| [Stack-chan](../robots/stack-chan.md), the community's version | Apache-2.0 | yes; its character has a guideline of its own |
| [ESP32-S3-BOX-3](https://github.com/espressif/esp-box) by Espressif | Apache-2.0: schematics, board and case | yes |
| [ElectronBot](../robots/electronbot.md) | GPL-3.0 | yes, with everything open |
| [Tiny Engineer](https://github.com/jamro/tiny-engineer), a desk robot for coding agents | CERN-OHL-S hardware, MIT software, name and logo kept out | yes, with the hardware open and another name |
| [Lilka](https://github.com/lilka-dev/lilka), a handheld console | GPL-2.0 | yes, with everything open |
| [Easyduino](https://github.com/Hanqaqa/Easyduino), common boards drawn again | CERN-OHL-P | yes |
| [Coglet](../robots/coglet.md) | CC BY-NC and MIT | not its body |

Check the file itself before you rely on this table: licences change, and one repository often holds several.

## Licensing your own

1. **Hardware:** CERN-OHL-S if copies must stay open, CERN-OHL-P or Apache-2.0 if not. The S text asks a seller to give
   each buyer the complete source or say where it is [3].
2. **Software:** Apache-2.0 or MIT. **Texts and pictures:** CC BY.
3. **Say which licence covers which folder,** in the README and with a `LICENSE` file in each. One licence for
   everything works too, if it is one for software.
4. **Keep your name and logo out** in one sentence. Others may build your robot, not pretend to be you.
5. **List what you took from others,** with its licence, before you publish. One non-commercial part in the middle makes
   the whole robot non-commercial.
6. **A badge:** the Open Source Hardware Association certifies designs. You declare it yourself and repeat it every
   year, and everything of yours must be open [5].

### A repository people can build from

The clearest layout we found is [AIOsense](https://github.com/Schluggi/AIOsense), a room sensor under MIT:

| Folder | What is in it |
|---|---|
| `kicad/` or `cad/` | the source files, which one can edit |
| `schematic/` | the same as PDF, for people without KiCad |
| `bom/` | one parts list for each version |
| `production/` | the files that went to the factory: Gerbers, parts list, positions |
| `case/`, `firmware/`, `docs/`, `images/` | as they say |

- **Tag what you ordered.** The files of a release must be those of the boards people hold.
- **One pin list makes the labels and the documents.** We found a maker's table that gave two pins to two ports each.
  Write the pins once and generate the rest.

## When the answer changes

- **Your buyer is a company with lawyers:** some refuse GPL and CERN-OHL-S. Choose before you publish: you cannot take a
  licence back from those who have it.
- **Somebody else wrote part of it:** you need their agreement to change the licence.
- **A design is patented or carries a brand:** a licence for the files does not give you those.

## Sources

1. [Choose a License: no license](https://choosealicense.com/no-permission/), accessed 2026-12-24
2. [Creative Commons: frequently asked questions](https://creativecommons.org/faq/), accessed 2026-12-24
3. [CERN-OHL-S-2.0, the text, sections 3 and 4](https://spdx.org/licenses/CERN-OHL-S-2.0.html), accessed 2026-12-24
4. [OSHWA: definition of open source hardware](https://oshwa.org/resources/open-source-hardware-definition/), accessed 2026-12-24
5. [OSHWA: requirements for certification](https://certification.oshwa.org/requirements.html), accessed 2026-12-24
