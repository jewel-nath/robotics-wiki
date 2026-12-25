# Applications

One page per area, such as agriculture or health: the problems with sourced numbers, the products and projects that already exist, where
the area is crowded or thin, the gaps, and project ideas by budget. Read your area's page before choosing what to build.

<!-- index:start -->
| Application | Scope | Products | Projects | Ideas | Verified |
|---|---|---|---|---|---|
| [Agriculture](agriculture.md) | Crop, livestock, aquaculture and post-harvest systems that use robotics, AI or IoT, commercial and open; forestry, food processing and farm finance are out. | 36 | 28 | 14 | 2026-11-29 |
| [Cities and transport](cities-and-transport.md) | Urban services and transport by road, rail and river, with Bangladesh's numbers first; no face recognition or tracking of the public, so ideas count and never identify; rescue after disasters is on the defense page. | 19 | 18 | 13 | 2026-11-29 |
| [Defense and security](defense.md) | Non-lethal military, border, demining and disaster-rescue systems that use robotics, AI or IoT, commercial and open; weapons, targeting and armed payloads are out, and platforms with armed variants appear only in unarmed roles. | 32 | 31 | 17 | 2026-11-29 |
| [Desktop pets and focus companions](desktop-pets.md) | Desktop and pocket companion devices - screen-face pets, desk robots, ESP32 LLM voice assistants and focus gadgets - with Bangladesh's numbers first; education robots get their own page; children's AI toys appear only for their safety lessons; ideas are focus aids, never mental-health or medical devices. | 29 | 22 | 10 | 2026-11-29 |
| [Disaster, climate and water](disaster-and-water.md) | Natural and urban hazards and drinking water, with Bangladesh's numbers first; searching collapsed buildings is on the defense page, and hazard ideas are tested only with safe sources and models. | 21 | 12 | 13 | 2026-11-29 |
| [Education, learning boards and kits](education.md) | Boards, kits and small robots for learning electronics, code and robotics at school, university or home, with Bangladesh's numbers first; toys for small children, plain programming courses and large research robots are out; desk pets have their own page. | 22 | 14 | 11 | 2026-12-24 |
| [Health and care](health-and-care.md) | Clinics, hospitals, public health, disability and elderly care, with Bangladesh's numbers first; ideas are screening and alerting aids, never treatment, and need a clinical partner and approval before use on patients; disaster rescue is on the defense page. | 20 | 14 | 14 | 2026-11-29 |
| [Home, shops and daily life](home-and-daily-life.md) | Household safety, energy and water, chores, and small shops and vendors, with Bangladesh's numbers first; elderly care and disability aids are on the health page; gas and mains ideas are tested only with safe gases and low-voltage models. | 22 | 16 | 12 | 2026-11-29 |
| [Industry and manufacturing](industry.md) | Factories, workshops, warehouses, construction sites and energy maintenance, with Bangladesh's numbers first; ideas assist workers rather than replace them and never replace a mechanical safety device; pharmaceuticals, leather processing and warehouses were barely researched. | 21 | 13 | 14 | 2026-11-29 |
<!-- index:end -->

## How to pick a project

1. **Choose the area where you can reach a real user:** a farmer, a clinic, a factory floor, a
   fire station, a shopkeeper. Every winning entry in the research had one.
2. **Pick an idea in a thin sub-area.** Each page lists what is crowded and what is overdone at
   showcases; avoid those as the main idea.
3. **State the problem in one sentence with the page's sourced number.**
4. **Plan the proof:** a safe, repeatable test rig for the demo, and a baseline to beat, such as the
   user's current method or a borrowed reference instrument.

## Best picks across areas

Chosen for a large, sourced problem, little existing open work, a safe demo, and robotics, AI and
IoT together where the problem allows. The numbers and their sources are on each page.

| Project | Area | Tier | Why it stands out |
|---|---|---|---|
| Cylinder Guardian | [Home and daily life](home-and-daily-life.md#project-ideas) | ≤ $100 | 920 cylinder-leak fires and 121 explosions in 2025; weight, gas sensor and an automatic valve check each other |
| Solar crossing warning | [Cities and transport](cities-and-transport.md#project-ideas) | ≤ $100 | Most track deaths happen at level crossings, and 1,321 unauthorised crossings have no gate or power |
| Launch overload sentinel | [Cities and transport](cities-and-transport.md#project-ideas) | ≤ $100 | 1,021 waterway deaths in five and a half years; no overload monitor has been deployed |
| Anti-habituation crop guardian | [Agriculture](agriculture.md#project-ideas) | ≤ $100 | Spotting crop-raiding animals is solved; a deterrent that keeps working is not |
| Perimeter sentinel | [Defense](defense.md#project-ideas) | ≤ $100 | One build serves border posts and farms; report false alarms per day, which killed earlier systems |
| Drip Watch | [Health and care](health-and-care.md#project-ideas) | ≤ $100 | Tens of thousands of dengue admissions a year, in wards at 178% occupancy |
| ESP-MiniPet focus companion | [Desktop pets](desktop-pets.md#project-ideas) | ≤ $100 | Talking ESP32 pets are viral but commoditised; none ties its mood to finished work and proves it over two weeks |
| Haor lightning beacon | [Disaster and water](disaster-and-water.md#project-ideas) | ≤ $100 | Hundreds of lightning deaths a year, and the national lightning network no longer works |
| Septic-tank pre-entry probe | [Disaster and water](disaster-and-water.md#project-ideas) | ≤ $500 | Workers keep dying in tanks with no national count; the Indian cleaning robot costs Rs 10–32 lakh |
| Tank gas-check crawler | [Industry](industry.md#project-ideas) | ≤ $500 | Nine ship-breaking workers died of gas in one tank in 2026 |
| Octopi-lite for TB smears | [Health and care](health-and-care.md#project-ideas) | ≤ $500 | About 78,000 TB cases are missed a year; a robotic stage plus AI for upazila labs |
| Transfer-station sorting cell | [Cities and transport](cities-and-transport.md#project-ideas) | ≤ $1,500 | Dhaka makes about 6,500 t of waste a day; commercial sorting robots cost hundreds of thousands |
| Chemical-warehouse scout | [Disaster and water](disaster-and-water.md#project-ideas) | ≤ $1,500 | The Sitakunda depot fire killed at least 47, firefighters among them |

## How this list is kept

- Template: [templates/application.md](../../templates/application.md). Name a file after the area: `agriculture.md`.
- **Defense is non-lethal only:** no weapons, no targeting, no armed payloads.
- One row per product or project, with its price, status and source linked inline.
- An open project that earns its own page goes to `wiki/robots/` or `wiki/software/`, and the application page links it.
