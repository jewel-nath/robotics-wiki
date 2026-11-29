---
type: application
name: Agriculture
summary: Robots, AI and IoT on farms - what exists, from $1.4M laser weeders to $20 LoRa soil nodes; where the field is crowded or thin; the gaps smallholders still face; and project ideas from a ≤ $100 showcase build up.
tags: [agriculture, farming, agritech, smallholder, weeding, spraying, drones, livestock, poultry, aquaculture, pest-monitoring, irrigation, rice, lora, esp32, edge-ai, tinyml, showcase]
scope: Crop, livestock, aquaculture and post-harvest systems that use robotics, AI or IoT, commercial and open; forestry, food processing and farm finance are out.
segments: [weeding, spraying, scouting-and-disease, harvesting, pollination, pest-monitoring, irrigation-and-soil, livestock, poultry, aquaculture, post-harvest, guidance]
counts: {products: 36, projects: 28, ideas: 14}
related: [espressif-esp32-s3, esp-idf, arduino, platformio, yolo, opencv, ardupilot, px4, choose-an-mcu-and-firmware-stack]
evidence: researched
last_verified: 2026-11-29
sources:
  - {url: "https://johnkoetsier.com/laser-weeding/", title: "John Koetsier: Carbon Robotics LaserWeeder price and payback (Aug 2025)", accessed: 2026-11-29}
  - {url: "https://www.croplife.com/smart-tech/john-deere-customers-use-see--spray-technology-across-five-million-acres-in-2025/", title: "CropLife: See & Spray across five million acres in 2025", accessed: 2026-11-29}
  - {url: "https://agritechobservatory.review.fao.org/en/farmdroid-fd20", title: "FAO Agritech Observatory: FarmDroid FD20", accessed: 2026-11-29}
  - {url: "https://techcrunch.com/2026/04/15/monarch-tractors-collapse-ends-in-with-an-acquisition-by-caterpillar/", title: "TechCrunch: Monarch Tractor's collapse ends in an acquisition by Caterpillar", accessed: 2026-11-29}
  - {url: "https://agfundernews.com/salad-giant-taylor-farms-acquires-beleaguered-ai-powered-weeding-startup-farmwise", title: "AgFunder News: Taylor Farms acquires FarmWise", accessed: 2026-11-29}
  - {url: "https://www.therobotreport.com/agtech-startup-small-robot-company-shutting-down/", title: "The Robot Report: Small Robot Company shutting down", accessed: 2026-11-29}
  - {url: "https://en.wikipedia.org/wiki/EFishery", title: "Wikipedia: eFishery", accessed: 2026-11-29}
  - {url: "https://www.nutreco.com/en/news/nutreco-scales-intelligent-shrimp-farming-ecosystem-as-price-volatility-pressures-global-producers/", title: "Nutreco: Eruvaka shrimp farming ecosystem (May 2026)", accessed: 2026-11-29}
  - {url: "https://www.perennia.ca/wp-content/uploads/2025/08/Smart-Pest-Traps-Ag-Tech-Blog-Post-5.pdf", title: "Perennia: Smart pest traps (2025)", accessed: 2026-11-29}
  - {url: "https://www.halterhq.com/en-au/dairy/pricing", title: "Halter: dairy pricing (Australia)", accessed: 2026-11-29}
  - {url: "https://www.globalseafood.org/advocate/aqua-insights-excerpt-smart-water-quality-sensors-for-aquaculture/", title: "Global Seafood Alliance: smart water-quality sensors for aquaculture", accessed: 2026-11-29}
  - {url: "https://meta.farm.bot/v2025/farmbot/intro/licensing", title: "FarmBot docs: licensing", accessed: 2026-11-29}
  - {url: "https://github.com/geezacoleman/OpenWeedLocator", title: "OpenWeedLocator repository", accessed: 2026-11-29}
  - {url: "https://www.dlg.org/en/detail/-field-robot-event-2026-winners-announced-international-FRE", title: "DLG: Field Robot Event 2026 winners", accessed: 2026-11-29}
  - {url: "https://www.hortidaily.com/article/9730438/student-teams-win-big-at-2025-farm-robotics-challenge", title: "HortiDaily: 2025 Farm Robotics Challenge winners", accessed: 2026-11-29}
  - {url: "https://arxiv.org/pdf/1604.03169.pdf", title: "Mohanty et al.: Using deep learning for image-based plant disease detection (2016)", accessed: 2026-11-29}
  - {url: "https://cgspace.cgiar.org/server/api/core/bitstreams/fe955214-2ee7-490a-9f63-1d5a7fa09f96/content", title: "CGIAR: low-cost NPK sensors against laboratory tests", accessed: 2026-11-29}
  - {url: "https://www.frontiersin.org/articles/10.3389/fpls.2020.590889/full", title: "Frontiers in Plant Science: Nuru field accuracy against extension agents (2020)", accessed: 2026-11-29}
  - {url: "https://mdpi.com/2073-4441/14/24/4128", title: "MDPI Water: wireless alternate wetting and drying in rice (2022)", accessed: 2026-11-29}
  - {url: "https://academic.oup.com/tas/article/5/2/txab010/6119691", title: "Translational Animal Science: low-cost LoRa livestock sensor (2021)", accessed: 2026-11-29}
  - {url: "https://news.mongabay.com/2026/07/monkey-vs-machine-nepal-tests-ai-to-fight-crop-raiding-macaques/", title: "Mongabay: Nepal tests AI against crop-raiding macaques (Jul 2026)", accessed: 2026-11-29}
  - {url: "https://rikmakershub.github.io/RikAgriculture-Pro/sentinel.html", title: "RikMakersHub: Pulse Sentinel bill of materials", accessed: 2026-11-29}
  - {url: "https://mdpi.com/2075-1702/10/1/52", title: "MDPI Machines: ESP32-CAM add-on for pheromone traps (2022)", accessed: 2026-11-29}
  - {url: "https://hackaday.com/2020/05/21/open-agriculture-initiative-shuttered-amid-scandal", title: "Hackaday: MIT Open Agriculture Initiative shut down", accessed: 2026-11-29}
---

# Agriculture

What already exists where farming meets robots, AI and IoT, and what is still missing, for a team
choosing a farm project. Start with the short answer, the gaps and the project ideas; the tables
behind them show who built what, at what price, and what failed. Prices keep the currency and year
of their source. Researched on 2026-11-29 from company sites, papers, repos and trade press; most
performance figures are the makers' own. For military, border and rescue work see
[defense](defense.md); its perimeter sensing shares hardware with the crop-raiding ideas here.

## Short answer

- **≤ $100 showcase, strongest picks:**
  - **Anti-habituation crop guardian.** Spotting crop-raiding animals has been built many times;
    a deterrent that keeps working once the animals get used to it has not been proven.
  - **Rice-paddy water-level node.** Wireless water-level sensing for alternate wetting and drying
    saved more water than doing it by hand in trials [19], but no open, costed design exists.
  - **Pond dawn-oxygen guard.** Most small shrimp farmers cannot afford water-quality sensors [11].
  - **Smart pest-trap counter.** A commercial smart trap costs about $2,400 [9].
- **Bigger budget:** the phone-brained scouting rover with village disease alerts, or the
  greenhouse pollinator (a whole season is needed to show a yield effect).
- **For every idea:** measure it against a baseline, such as the farmer's own method or a borrowed
  reference instrument. Judges discount accuracy measured only in the lab: a PlantVillage leaf
  classifier fell from 99.35% to 31.4% on photos taken in other conditions [16].
- **Not as the main idea:** soil-moisture pumps, PlantVillage leaf classifiers, Bluetooth seed
  sowers, cheap NPK probes. Judges have seen them many times (see the end of the page).

## Existing products

| Name | Maker (country) | Problem | Robotics | AI | IoT | Price | Status |
|---|---|---|---|---|---|---|---|
| LaserWeeder G2 | Carbon Robotics (US) | Weeding vegetables without herbicide | Tractor-pulled laser implement | Weed and crop vision on GPUs | — | About $1.4M for 20 ft [1] | Active; over $100M revenue in the year to Jan 2026 ([R&A News](https://roboticsandautomationnews.com/2026/03/23/carbon-robotics-surpasses-100-million-in-annual-revenue-as-agricultural-ai-adoption-accelerates/100047)) |
| ARA | Ecorobotix (CH) | Spraying plant by plant | Towed spot sprayer | Per-plant detection | Subscription software | €105,000 ([Future Farming, 2023](https://www.futurefarming.com/ecorobotix-ara)) | Active; raised $150M in 2024–25 ([AgFunder](https://agfundernews.com/ecorobotix-doubles-down-on-ai-software-for-precision-spraying-after-150m-raise)) |
| See & Spray | John Deere (US) | Herbicide waste | Boom cameras and nozzles | Real-time weed detection | Logs the acres not sprayed, which set the fee | $5 per in-crop acre not sprayed [2] | Active; 5M+ acres and about half the non-residual herbicide in 2025 [2] |
| FD20 | FarmDroid (DK) | Seeding and weeding | Solar field robot | None: weeds around the seed positions it recorded | RTK-GNSS base | €75k–97k + VAT [3] | Active |
| Element gen2 | Aigen (US) | Weeding | Solar autonomous robot | Onboard vision | Fleet coordination | $50,000 a unit + $20,000 a fleet ([Future Farming, 2025](https://futurefarming.com/tech-in-focus/field-robots/aigen-launches-solar-powered-element-gen2-robot-for-weeding-crops)) | Active; 50 units in 2025 |
| Oz | Naïo (FR) | Market-garden weeding | Small electric robot | Navigation | — | €40,000 ([Future Farming, 2023](https://futurefarming.com/naio-oz-mechanical-weeding-robot-and-farmhand)) | Receivership June 2025, taken over Nov 2025 ([AgNavigator](https://agnavigator.com/Article/2025/11/11/how-naio-technologies-plots-its-comeback/)) |
| Vulcan | FarmWise (US) | Mechanical weeding | AI hoeing implement | Plant detection | — | unknown | Wound down 2025; bought by Taylor Farms [5] |
| Tom and Dick | Small Robot Company (UK) | Per-plant scouting and weeding | Field robots | Plant mapping | Field maps | unknown | Liquidated Feb 2024 [6] |
| BrijBot | TartanSense (IN) | Weeds in smallholder cotton | Spot-spray rig | Weed vision | — | Rs 1,500 an acre as a service ([YourStory, 2020](https://yourstory.com/2020/10/tech30-agritech-startup-farmers-weeds-robot-tartansense)) | Unclear; no news found after 2021 |
| Niqo sprayer | Niqo Robotics (IN) | Chemical overuse | Retrofit on existing sprayers | Deep-learning camera | — | unknown | Active; $13M Series B 2024 ([AgFunder](https://agfundernews.com/with-a-fresh-13m-niqo-robotics-aims-to-help-smallholders-lead-the-innovation-curve-in-ai-farming)) |
| Tertill | Franklin Robotics (US) | Garden weeds | Solar wheeled robot with a string trimmer | None found | — | $349 list ([Bob Vila](https://www.bobvila.com/articles/tertill-weeding-robot-review/)) | Merged with Harvest Automation 2023 ([Robot Report](https://www.therobotreport.com/tertill-maker-of-home-weeding-robot-merges-with-harvest-automation/)) |
| Plantix | PEAT (DE/IN) | Crop disease diagnosis | — | Image classification | Phone + cloud | Free | Active; 10M users, 80% in India ([FAO](https://agritechobservatory.review.fao.org/en/plantix-crop-doctor)) |
| Nuru | PlantVillage, Penn State (US), with IITA | Cassava and maize disease | — | Offline CNN on the phone | None needed | Free | Active; adding potato, yam and banana ([Penn State, 2025](https://www.psu.edu/news/research/story/grant-will-support-expanded-use-artificial-intelligence-crop-health)) |
| Thorvald | Saga Robotics (NO) | Powdery mildew | Row robot with UV-C at night | Fruit and flower counts | Row-level crop data | Service; price unknown | Active; about 30% of UK tabletop strawberries, company figure ([Fruitnet](https://www.fruitnet.com/fresh-produce-journal/saga-robotics-thorvald-platform-named-on-times-best-inventions-list/273019.article)) |
| Agras T100 | DJI (CN) | Spraying and spreading | 100 L drone | Obstacle sensing, route planning | — | Dealer only; one listing about $40,500 ([listing](https://www.aviationtrader.com.au/listing/for-sale/252911535/2026-dji-agras-t100-drones?print=1)) | Active |
| P150 Max | XAG (CN) | Spraying | 60 L drone | Autonomous routing | — | $21,675 at one dealer ([FBN](https://www.fbn.com/community/thread/cb08a9f8ab96e79a)) | Active |
| Flying Autonomous Robots | Tevel (IL) | Fruit-picking labour | Tethered picking drones on a mobile base | Fruit detection | — | unknown | Early commercial, company claim ([Tevel](https://www.tevel-tech.com/)) |
| SWEEPER | WUR and EU partners (NL) | Sweet-pepper harvesting | Arm on a greenhouse rail cart | 3D fruit detection | — | Research; 18% success in a normal crop, 24 s a fruit ([WUR](https://research.wur.nl/en/publications/development-of-a-sweet-pepper-harvesting-robot/)) | Ended 2018 |
| MK-V | Monarch Tractor (US) | Electric, driver-optional tractor | Autonomous tractor | Autonomy stack | Telematics | unknown | Defunct; assets to Caterpillar 2026 [4] |
| Burro | Burro (US) | Hauling in vineyards and nurseries | Follow-me carrier | Person following | Autonomy subscription | $24,500 ([RobotShop](https://robotshop.com/products/burro-burro-generation-82)) | Active; 300 units in 2024 ([Technical.ly](https://technical.ly/startups/robotics-philadelphia-burro-series-b-raise)) |
| SwarmBot | SwarmFarm (AU) | Broadacre autonomy | Carrier for implements | Spot-spray apps | Platform for outside developers | unknown | Active; 145+ bots ([QIC](https://www.qic.com/News-and-Insights/SwarmFarm-Robotics-Redefining-farming-with-autonomy)) |
| Hello Tractor | Hello Tractor (NG) | Smallholders can't reach tractors | — | Demand matching | GPS on tractors, SMS booking, mobile money | Service fee | Active ([GSMA, 2025](https://www.gsma.com/solutions-and-impact/connectivity-for-good/mobile-for-development/gsma_resources/mechanising-agriculture-and-digital-fleet-management-gsma/)) |
| Polly | Arugga with Biobest (IL/BE) | Tomato pollination | Rover that blows air at flowers | Flower readiness | — | 12-month lease | Active; 60 robots, growers report 2–5% more yield ([Fruitnet, 2025](https://www.fruitnet.com/eurofruit/biobest-launches-autonomous-polly-robot-for-tomato-pollination/273133.article)) |
| Polybee | Polybee (SG/UK) | Pollination, yield forecasts | Micro-drones | Flower and fruit vision | Forecast data | Fee per hectare | Pilots; claims 5–10% more yield ([AgFunder](https://agfundernews.com/polybee-raises-4-3m-to-automate-yield-forecasting-and-pollination-with-physical-ai-agents)) |
| Trapview | EFOS (SI) | Timing pest sprays | — | Pest ID from trap photos | Self-powered connected trap | About $2,400 + subscription [9] | Active |
| Astronaut A5 | Lely (NL) | Milking labour | Milking arm | Teat detection | — | No list price ([Lely](https://www.lely.com/gb/centers/midlands/what-cost-milking-robot)) | Active |
| Halter | Halter (NZ) | Fencing and herding | — (cues cattle by sound and vibration) | Behaviour models | Solar GPS collars + towers | From $9.90 a cow a month, Australian site [10] | Active; valued at about $2B in 2026 ([TNW](https://thenextweb.com/news/halter-series-e-virtual-fencing-cattle)) |
| Nofence | Nofence (NO) | Virtual fence for goats, sheep, cattle | — | Boundary cueing | Cellular collar + subscription | $199 goat or sheep, $289 cattle, US 2025 ([Farms.com](https://farms.com/ag-industry-news/nofence-lowers-prices-and-extends-warranty-in-u-s-753.aspx)) | Active |
| Spoutnic, Octopus | Tibot, Octopus Biosafety (FR) | Poultry litter and disinfection | Barn rovers | — | — | Spoutnic €6,800 ([Pleinchamp, 2019](https://www.pleinchamp.com/machinisme/actualites-machinisme/spoutnic-le-robot-qui-envoie-les-poules-en-l-air/)) | Tibot closed; Octopus taken over, 3 staff ([JDE](https://www.lejournaldesentreprises.com/article/bertrand-lavergne-pdg-doctopus-biosafety-notre-rapprochement-avec-taw-nous-redonne-de-la-confiance-2130382)) |
| smartAMCU | Stellapps (IN) | Milk quality and payment for smallholders | — | Analytics | Collection unit; SMS to the farmer | Install fee + monthly | Active; 2M farmers ([WEF](https://www.weforum.org/organizations/stellapps/)) |
| eFishery feeder | eFishery (ID) | Pond feeding | Auto-feeder | Feeding logic | App control | unknown | Collapsed after fraud: about 24k real feeders against 400k claimed [7] |
| Umitron Cell | Umitron (JP/SG) | Overfeeding in sea pens | Solar feeder | Appetite index from video | Remote video and control | unknown | Active ([Umitron](https://umitron.com/service.html)) |
| ShrimpTalk, PondGuard | Eruvaka, owned by Nutreco (IN) | Shrimp feeding, water quality | Auto-feeders | Acoustic feeding detection | Pond sensors | unknown | Active; 60k devices in 12 countries [8] |
| Iron Ox | Iron Ox (US) | Robotic greenhouse | Mobile robot + arm | Plant inspection | — | — | Bankrupt 2023 ([AgFunder](https://agfundernews.com/mushroom-vertical-farming-company-smallhold-files-for-bankruptcy-firm-in-worse-financial-shape-than-previously-disclosed)) |
| Fasal | Fasal (IN) | Irrigation and spray advice for orchards | — | Crop and disease forecasts | Field sensors + SaaS | Device + subscription | Active; Rs 100 crore Series A 2023 ([IIFL](https://www.indiainfoline.com/news/markets/fasal-raises-rs-100-crore-in-series-a-funding-led-by-tdk-ventures-and-bii)) |
| ColdHubs | ColdHubs (NG) | Spoilage after harvest | — (solar cold rooms) | — | — | ₦100 a crate a day; a room costs about $27k to build ([REEEP](https://reeep.org/wp-content/uploads/2024/11/SOARING-fact-sheet-solar-cooling.pdf)) | Active; 58 cold rooms in 2024 ([IIR](https://iifiir.org/en/news/cooling-as-a-service-in-nigeria-coldhubs-2024-impact-report)) |

## Open, student and maker projects

| Name | Who (country) | Problem | Robotics | AI | IoT | Cost | Licence |
|---|---|---|---|---|---|---|---|
| FarmBot | FarmBot Inc. (US) | Sowing, watering, weeding a small plot | 3-axis gantry with tool changer | Camera; weed features not checked | Raspberry Pi + web app | Genesis kit $5,995 ([West3D, 2026](https://west3d.com/products/farmbot-genesis-v1-7-complete-smart-cnc-farming-solution)); early DIY parts $2,700–3,000 ([BOM](https://genesis.farm.bot/v1.2/Extras/bom)) | Hardware CC0, software MIT [12] |
| Acorn | Twisted Fields (US) | Solar rover for small vegetable farms | Four-wheel steering, ODrive, open RP2040 motor board | not checked | Raspberry Pi | unknown | Apache-2.0 ([GitHub](https://github.com/Twisted-Fields)) |
| OpenWeedLocator (OWL) | Univ. of Sydney team (AU) | Spot-spraying weeds | Relay-driven solenoid valves | Green detection; optional Coral TPU for weeds among crop | Standalone | About $400 ([Raspberry Pi Magazine](https://magazine.raspberrypi.com/articles/open-weed-locator)) | MIT [13] |
| Insect Detect | M. Sittinger (DE) | Insect monitoring | — | YOLO on a Luxonis OAK-1, Pi Zero 2 W host | Logs to SD card | About €660, 2024 build ([docs](https://maxsitt.github.io/insect-detect-docs/hardware/2024_components)) | GPL-3.0 |
| ESP32-CAM trap add-on | Schrader et al. | Counting codling moths in delta traps | — | Image capture | not checked | Target about $30 a trap; board about $20 [23] | Stated open |
| AgOpenGPS | Farmer community | Tractor guidance and autosteer | Steering motor or hydraulic valve | None: GNSS and control | RTK corrections over NTRIP | DIY from about €500 ([Future Farming](https://www.futurefarming.com/agopengps)) | Open; licence not checked |
| OpenSprinkler | OpenSprinkler (US) | Weather-adjusted irrigation | Valve control | Weather rules, not ML | Wi-Fi + weather data | $135–203; Raspberry Pi version $70–88 ([store](https://opensprinkler.com/product/opensprinkler/)) | Design files on GitHub |
| Vinduino | R. van der Lee (US) | Vineyard irrigation | Valves | — | LoRa | unknown | Open; Best Product, 2015 Hackaday Prize ([Hackaday](https://hackaday.com/2015/11/18/water-saving-agricultural-system-wins-best-product)) |
| LoRa Soil Moisture Sensor V3 | Makerfabs (CN) | Field soil moisture | — | — | LoRa or LoRaWAN | $19.90 ([Makerfabs](https://www.makerfabs.com/lora-soil-moisture-sensor-v3.html)) | Open, vendor claim |
| Paddy water-level sensors | Pham et al. (VN); LUMS (PK) | Alternate wetting and drying in rice | — | — | Wireless; LUMS uses LoRa | Not published; 13–20% more water saved than doing AWD by hand [19] | Not stated |
| LoRa livestock sensor | Virginia Tech (US) | Locating pastured animals | — | None yet (raw IMU) | LoRa to a Dragino gateway | $24 a sensor + $60 gateway; 40–60% packet loss [20] | Code open |
| OpenCollar | Smart Parks and partners (NL) | Wildlife and livestock tracking | — | — | LoRaWAN, GPS, IMU | unknown | Open ([wiki](https://wiki.smartparks.org/devices/opencollar/)) |
| EleTect 2.0 | Abhinav Krishna | Elephant early warning | — | Elephant vision on Grove Vision AI V2; sound model on XIAO ESP32S3 | LoRa-E5, later Meshtastic; solar | unknown | not checked ([Hackster](https://www.hackster.io/abhinav123krish/eletect-2-0-76abc2)) |
| TrunkLink V2 | CodersCafe | Human–elephant conflict | — | Edge Impulse behaviour model, 96% self-reported | LoRa perimeter nodes | unknown | not checked ([GitHub](https://github.com/CodersCafeTech/TrunkLink-V2)) |
| Kheti Kavacha | vilaksh01 | AI scarecrow against elephants | — (sound and LEDs) | Edge Impulse with mmWave radar on a Pi | not checked | unknown | not checked ([Hackster](https://www.hackster.io/vilaksh01/kheti-kavacha-a-tiny-machine-vision-powered-ai-scarecrow-8eb02d)) |
| BoarMap | Hackster team | Wild boar entering fields | — | Edge Impulse audio; alerts after a run of detections | LoRaWAN over TTN | unknown | Code published ([Hackster](https://www.hackster.io/534487/boarmap-detect-alert-boar-intrusions-56a564)) |
| Pulse Sentinel | RikMakersHub (IN) | Keeping monkeys, boar and cattle off crops | — | None: random 3–8 s bursts, 2–12 kHz sweeps, nodes out of sync | Solar + recycled 18650 | BOM about ₹485 [22] | not checked; no field data |
| FarmGuard | Samith | Wildlife alerts | — | HuskyLens recognition | Blues Notecard cellular, SMS | unknown | not checked ([Tom's Hardware](https://www.tomshardware.com/raspberry-pi/raspberry-pi-farmguard-uses-ai-to-detect-troublesome-wildlife-and-alert-farmers)) |
| Macaque AI | Madan Bhandari Univ., Tribhuvan Univ. (NP) | Monkeys raiding crops | Ultrasonic deterrent, bench-tested only | Detector 91.7% mAP; behaviour classifier about 88% | Phone alerts | unknown | — [21] |
| VAJRA | DY Patil students (IN) | Wild animals entering farms | Motorised 3–4 m pole | None: vibration + PIR | 20 W solar | Not stated; team reports 30–50% less crop loss ([NITI Frontier Tech](https://frontiertech.niti.gov.in/story/a-non-lethal-animal-deterrent-system-is-cutting-crop-losses-in-maharashtra/)) | Not stated |
| mCrops, AdSurv | Makerere AI Lab (UG) | Cassava disease surveillance | — | Offline phone model | Crowdsourced reports | unknown | Not stated ([arXiv](https://arxiv.org/pdf/1908.07047.pdf)) |
| Leaf disease on ESP32-CAM | Rivitti, Sanduleanu, Sciaky | Leaf disease | — | Edge Impulse on ESP32-CAM | Serial output only | unknown | GPL-3.0+ ([Hackster](https://www.hackster.io/538517/embedded-ai-for-real-time-leaf-disease-detection-c9ca46)) |
| ESP32 pond monitor | Preprint authors (BD) | Fish-pond water quality | — | — | ESP32 + pH + turbidity | unknown | Stated open ([Preprints, 2025](https://www.preprints.org/manuscript/202512.2326)) |
| Poultry sound TinyML | PLOS ONE 2025 authors | Flock welfare by sound | — | Spectral features + 1D CNN | not checked | unknown | Open-access paper ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC11737726/)) |
| Student seed sowers | Jorhat, PES Mandya and others (IN) | Sowing labour | Arduino rovers; 431 seeds a minute | — | Bluetooth | None found | — ([IJERT](https://www.ijert.org/design-and-development-of-a-low-cost-bluetooth-controlled-seed-sowing-machine-ijertv15is040705)) |
| Sowbot, Open Weeding Delta | Agroecology-Lab | Seeding and weeding small farms | Rover; delta-arm weeder | Row following; weed segmentation | ROS 2 Jazzy | unknown | not checked ([GitHub](https://www.github.com/Agroecology-Lab/Open-Weeding-Delta)) |
| AgriCruiser | UCLA (US) | Over-the-row weeding | T-slot chassis; mechanical uprooting | not checked | — | $5,000–6,000 ([arXiv, 2025](https://arxiv.org/html/2509.25056v2)) | Open; licence not checked |
| OpenAg Food Computer | MIT Media Lab (US) | Indoor "climate recipes" | — (grow chamber) | Planned | Sensors + cloud | — | Shut down 2020: demo plants were not grown in the units [24] |

Open projects that earn their own page: FarmBot and Acorn (`wiki/robots/`), OpenWeedLocator,
AgOpenGPS and Insect Detect (`wiki/tools/` or `wiki/software/`).

## Competitions

| Competition | Task | Recent winners and what set them apart |
|---|---|---|
| Field Robot Event (Europe) | Maize rows without GNSS or prior maps; a damaged plant costs a 2 m penalty ([rules 2025](https://fieldrobot.nl/event/wp-content/uploads/2025/05/FRE2025_RULES_v3_0-1.pdf)) | 2026: Team Acorn (Osnabrück, not the Twisted Fields rover) won 4 tasks; FarmBeast (Maribor) won Freestyle by hoeing with an arm [14] |
| ASABE Robotics | 2025: collect and sort eggs; 2026: simulated corn field ([ASABE](https://asabe.org/robotics)) | 2026 Advanced: Mississippi State, also best design report ([MSU](https://www.urcd.msstate.edu/news/2026/07/maroon-robotics-team-earns-first-place-advance-division-2026-asabe-students-robotics)) |
| Farm Robotics Challenge 2025 | Open brief | Drone launched from a mobile mixing base won $20k; a drone with a ground robot finding pineapple blooms won $10k; one sharp crop problem each [15] |
| ABU Robocon 2024 "Harvest Day" | Plant seedlings, harvest paddy, fill silos ([rulebook](https://aburobocon2024.vtv.gov.vn/assets/rulePdfs/Robocon%202024%20Rulebook%20-%20revision%201.0.pdf)) | CUHK, Hong Kong ([VietnamPlus](https://en.vietnamplus.vn/chinas-hong-kong-team-crowned-champion-at-abu-robocon-2024-post292491.vnp)) |
| Robotics for Good Youth Challenge 2025–26 | Food security, ages 12–18, local materials ([FAO](https://www.fao.org/newsroom/detail/fao-and-itu-launch--robotics-for-good---youth-challenge-2025-2026--to-tackle-global-food-insecurity/en)) | Final in Geneva, July 2026; winners not found |
| PARC 2025 (Senegal) | Fertiliser implement for the PARC AgRobot ([docs](https://parc-robotics.github.io/documentation-2025/competition-instructions/phase-1/design-track)) | DAUST won the design track with targeted-fertiliser control ([IFAC](https://ifac-control.org/activities/pan-african-robotics-competition-parc-2025-industry-5-0-shaping-the-future-of-africa-through-innovation/)) |

## Crowded and thin

| Sub-area | Commercial | Open and maker | Verdict |
|---|---|---|---|
| Weed control | The densest: Carbon, Ecorobotix, Deere, FarmDroid, Aigen | OWL, Acorn, AgriCruiser; nothing under $500 | Crowded for big farms, thin for small plots |
| Spraying drones | DJI and XAG lead; India pays 80% of a drone, up to ₹8 lakh, for women's groups ([Namo Drone Didi](https://en.wikipedia.org/wiki/Namo_Drone_Didi_Scheme)) | ArduPilot builds | Crowded |
| Disease from leaf photos | Plantix, Nuru | Many phone and ESP32-CAM builds | Very crowded; field evidence thin |
| Soil moisture, irrigation | CropX, Fasal | OpenSprinkler, Vinduino, Makerfabs | Very crowded |
| Paddy water (AWD) | — | Pham et al., LUMS, both closed | Thin |
| Pest traps | Trapview; FarmSense at $300 a sensor a season ([TechCrunch](https://techcrunch.com/2022/01/07/farmsense-agtech-machine-learning-crops/)) | Insect Detect, ESP32-CAM trap | Thin for cheap, crop-specific traps |
| Wildlife crop raiding | — | Seven projects above | Crowded on detection, thin on proven deterrence |
| Harvesting, pollination | Tevel, Polly, Polybee; Tortuga sold 2025 ([AgFunder](https://agfundernews.com/oishii-acquires-tortuga-agtechs-ip-assets-and-engineering-team-to-supercharge-its-vertical-farms)), Abundant shut 2021 | — | Thin; nothing for smallholder crops |
| Livestock collars | Halter, Nofence | VT sensor, OpenCollar | Thin for open, costed, solar collars |
| Poultry, aquaculture ponds | French poultry robots failed; eFishery collapsed; Eruvaka | Pond monitors, poultry audio papers | Thin; dissolved oxygen is the bottleneck |
| Post-harvest storage | ColdHubs sells cooling, not sensing | — | Thin |
| Indoor robotic farms | Iron Ox, Plenty (Chapter 11, 2025, [TechCrunch](https://techcrunch.com/2025/03/24/vertical-farming-company-plenty-files-for-bankruptcy-after-raising-nearly-1b)) | OpenAg | A cautionary tale |

## What works and what failed

**What the successful ones share:**
- **The price follows the saving.** Deere charges only for acres it did not spray [2]; Carbon
  claims payback in under three years [1].
- **No big upfront price.** Halter rents collars [10], Polly is leased, ColdHubs charges per crate,
  SunCulture sells solar pumps at KES 3,900 a month ([SunCulture](https://sunculture.io/)), and
  Hello Tractor and BrijBot sell a service. Smallholders adopt pay-as-you-go, not hardware.
- **They add to what farmers own:** See & Spray, Niqo and SwarmFarm build on existing machines.
- **One narrow job done reliably:** Saga only treats mildew with UV-C at night.
- **A channel partner sells them:** Arugga through Biobest, Eruvaka through Nutreco.
- **They are compared with people in the field.** Nuru scored 65% against 40–58% for extension
  agents and 18–31% for farmers, and 74–88% when six leaves were checked [18].

**Why notable ones failed:**
- **Hardware burns capital.** Monarch lost its contract manufacturer and was sued by a dealer
  ([TechCrunch, 2025](https://techcrunch.com/2025/11/19/monarch-tractor-preps-for-layoffs-and-warns-employees-it-may-shut-down));
  FarmWise raised $65M and still wound down [5]. Small Robot Company [6], Naïo and Octopus
  failed to raise their next rounds.
- **Harvesting is hard.** SWEEPER picked 18% of fruit in a normal crop; Abundant ran out of money.
- **Shocks and fraud.** Tibot fell to Covid, avian flu and the war in Ukraine
  ([Réussir](https://www.reussir.fr/volailles/robots-avicoles-tibot-cesse-ses-activites));
  eFishery overstated its feeders about 16 times [7]; OpenAg showed demos it had not grown [24].
- **Platforms retire.** Microsoft FarmBeats closed in 2023, and its successor was due to close in
  2025 ([Microsoft Learn](https://learn.microsoft.com/azure/data-manager-for-agri/overview-azure-data-manager-for-agriculture)).

## Gaps

1. **Village-scale pest monitoring.** Smart traps cost about $2,400 [9] or $300 a sensor a season;
   no open ESP32 counter for fall armyworm was found.
2. **Dawn oxygen alerts for small ponds.** 90–95% of Vietnam's shrimp farmers are small-scale and
   cannot afford sensors [11]; cheap dissolved-oxygen probes need constant calibration.
3. **Deterrents that keep working.** Detection is solved many times over; Pulse Sentinel has no
   field data and the Nepal deterrent was tested only on a bench [21].
4. **Paddy AWD at smallholder price.** The water saving is proven [19]; no open design is costed.
5. **A livestock collar without a cellular fee.** The open prototype lost 40–60% of packets [20].
6. **Small poultry sheds:** no affordable monitoring, and few public poultry sound datasets.
7. **Stored grain and small cold rooms:** nothing cheap watches heat, moisture or insects.
8. **Small-plot weeding under $500.** Robots start at €40,000; open rovers cost $5,000–6,000.
9. **Valid low-cost soil nutrient tests.** Cheap NPK probes scored R² 0.00006–0.25 against
   laboratory tests [17].
10. **Disease alerts for a whole village, from models trained on local field photos.**
11. **Harvesting or pollination for smallholder crops** such as chilli, okra and gourds: none.
12. **Billing for shared small equipment** such as power tillers and sprayer pumps.

## Project ideas

Tier is a design target, not a price: price the parts list before buying. Sourced anchors:
ESP32-CAM about $20 [23]; LoRa soil node $19.90; the open collar's parts were $4 board, $8 IMU, $5
GPS and $7 LoRa radio, with a $60 gateway [20]; Pulse Sentinel's full BOM about ₹485 [22].

| Idea | Problem | Robotics | AI | IoT | Tier | Builds on | Main risk |
|---|---|---|---|---|---|---|---|
| Anti-habituation crop guardian | Monkeys, boar and birds learn to ignore deterrents | Servo decoy arm and strobe on a pan-tilt head | Camera or mmWave detects the animal; logs which random deterrent mix made it leave | LoRa nodes fire out of sync; raid log on a phone | ≤ $100 | Pulse Sentinel, Kheti Kavacha; gap 3 | Proof needs field trials with real animals |
| Paddy water node | Farmers walk to every field to check water depth | Servo-driven inlet gate | Predicts when water falls to the irrigation threshold, from weather | Ultrasonic level in the AWD tube; LoRa | ≤ $100 | Pham et al., LUMS; gap 4 | Mud and condensation in the tube; range over paddy |
| Pond dawn-oxygen guard | Fish die when oxygen crashes before dawn | Floating solar unit; relay runs the aerator | Predicts dawn oxygen risk from temperature, pH, weather and time | LoRa or SMS alerts | ≤ $100 without a DO probe | PondGuard, the ESP32 pond monitor; gap 2 | Training needs real DO readings: borrow a meter |
| Smart pest-trap counter | Sprays are mistimed; moths are counted by hand | Servo advances the sticky tape | Counts moths in photos, on a phone or ESP32-S3 | ESP32-CAM + LoRa; spray alert | ≤ $100 | Trapview, the ESP32-CAM trap; gap 1 | Small overlapping moths at low resolution; labelled data |
| Spot-spray cart | Knapsack sprayers cover the whole plot | Push cart with a solenoid nozzle; motorised as a stretch | Weed and crop detection | Logs litres saved | ≤ $100 | See & Spray, BrijBot, OWL; gap 8 | Delay from seeing to spraying; changing light |
| Poultry shed health node | Heat, ammonia and respiratory disease kill birds | Servo vent flap or fan relay | Cough sounds (Edge Impulse); huddling in camera frames | Ammonia, temperature, humidity; LoRa | ≤ $100 | Poultry sound TinyML; gap 6 | Little labelled audio; ammonia sensor drift |
| LoRa livestock collar | Herding labour, theft, illness noticed late | Servo gate or feeder for tagged animals | On-collar grazing, ruminating, resting; sound-only boundary cue | GPS + LoRa, summaries only | ≤ $100 for a collar and gateway | VT sensor, Nofence without the fee; gap 5 | Battery life; weatherproofing |
| Phone-brained scouting rover | Scouting for disease takes a long walk | Cheap chassis, ESP32 motor control | Old phone follows the row and runs an offline disease model, six leaves a plant | Geotagged hotspots; SMS to neighbours | Stretch | Nuru, Field Robot Event tasks; gap 10 | Traction, glare, phone heat; few local field photos |
| Soil test-strip reader | Cheap NPK probes are unreliable | Servo indexes strips in a printed light box | Colour correction and strip reading on an ESP32-CAM | Results to a phone | ≤ $100 | Gap 9 | Kit chemistry varies by batch; lighting |
| Grain-bag sentinel | Insects and mould destroy stored grain | — | Tells insect CO₂ rise from moisture trouble | CO₂, temperature, humidity; LoRa | ≤ $100 with eCO₂, more with NDIR | Gap 7 | eCO₂ sensors do not measure real CO₂ |
| Appetite-aware fish feeder | Overfeeding wastes the biggest cost | Servo feeder stops when fish stop eating | TinyML classifies feeding sounds from a piezo hydrophone | Feed logs | ≤ $100 | ShrimpTalk, Umitron | Pump and aerator noise |
| Seed-drop checker | Missed seeds leave gaps in rows | Existing Arduino seeder | Break-beam or camera confirms each drop and maps gaps | LoRa | ≤ $100 | Student seed sowers | Metering reliability |
| Greenhouse pollinator | Poor pollination without bees | Rail cart with a fan or vibration motor | Finds open flowers with a phone camera | — | Stretch | Polly, Polybee; gap 11 | A yield effect takes a season |
| Shared-tool tag | Small equipment can't be billed fairly | — | Tells work from idling and transport | GPS, accelerometer, LoRa or SMS | ≤ $100 | Hello Tractor; gap 12 | GPS precision on small plots |

### Overdone at showcases

These turned up again and again in the research; the judgement that judges are tired of them is
ours.

- **Soil-moisture sensor, pump and dashboard.** Science Buddies publishes it as a stock project
  ([Science Buddies](https://www.sciencebuddies.org/science-fair-projects/project-ideas/PlantBio_p055/plant-biology/arduino-automatic-plant-watering)).
- **A leaf-disease classifier trained on PlantVillage,** which fails on field photos [16].
- **A Bluetooth or remote-control seed sower.**
- **A "smart farm" dashboard** that shows readings but decides nothing.
- **An NPK fertiliser advisor** on a probe its maker calls reference only
  ([DFRobot](https://wiki.dfrobot.com/sen0605/)).
- **A PIR or camera animal alarm with a buzzer.** Experts say alerts alone fail and animals get
  used to a single deterrent [21].

**Twists that won:** one sharp crop problem (pineapple blooms, corn tassels, deer on small farms
[15]); robots working together, such as a drone with a ground robot [15]; manipulation rather than
only sensing [14]; field results against a human baseline [18]; and a very low cost with a
design against habituation [22].

## Sources

1. [John Koetsier: Carbon Robotics LaserWeeder price and payback (Aug 2025)](https://johnkoetsier.com/laser-weeding/), accessed 2026-11-29
2. [CropLife: See & Spray across five million acres in 2025](https://www.croplife.com/smart-tech/john-deere-customers-use-see--spray-technology-across-five-million-acres-in-2025/), accessed 2026-11-29
3. [FAO Agritech Observatory: FarmDroid FD20](https://agritechobservatory.review.fao.org/en/farmdroid-fd20), accessed 2026-11-29
4. [TechCrunch: Monarch Tractor's collapse ends in an acquisition by Caterpillar](https://techcrunch.com/2026/04/15/monarch-tractors-collapse-ends-in-with-an-acquisition-by-caterpillar/), accessed 2026-11-29
5. [AgFunder News: Taylor Farms acquires FarmWise](https://agfundernews.com/salad-giant-taylor-farms-acquires-beleaguered-ai-powered-weeding-startup-farmwise), accessed 2026-11-29
6. [The Robot Report: Small Robot Company shutting down](https://www.therobotreport.com/agtech-startup-small-robot-company-shutting-down/), accessed 2026-11-29
7. [Wikipedia: eFishery](https://en.wikipedia.org/wiki/EFishery), accessed 2026-11-29
8. [Nutreco: Eruvaka shrimp farming ecosystem (May 2026)](https://www.nutreco.com/en/news/nutreco-scales-intelligent-shrimp-farming-ecosystem-as-price-volatility-pressures-global-producers/), accessed 2026-11-29
9. [Perennia: Smart pest traps (2025)](https://www.perennia.ca/wp-content/uploads/2025/08/Smart-Pest-Traps-Ag-Tech-Blog-Post-5.pdf), accessed 2026-11-29
10. [Halter: dairy pricing (Australia)](https://www.halterhq.com/en-au/dairy/pricing), accessed 2026-11-29
11. [Global Seafood Alliance: smart water-quality sensors for aquaculture](https://www.globalseafood.org/advocate/aqua-insights-excerpt-smart-water-quality-sensors-for-aquaculture/), accessed 2026-11-29
12. [FarmBot docs: licensing](https://meta.farm.bot/v2025/farmbot/intro/licensing), accessed 2026-11-29
13. [OpenWeedLocator repository](https://github.com/geezacoleman/OpenWeedLocator), accessed 2026-11-29
14. [DLG: Field Robot Event 2026 winners](https://www.dlg.org/en/detail/-field-robot-event-2026-winners-announced-international-FRE), accessed 2026-11-29
15. [HortiDaily: 2025 Farm Robotics Challenge winners](https://www.hortidaily.com/article/9730438/student-teams-win-big-at-2025-farm-robotics-challenge), accessed 2026-11-29
16. [Mohanty et al.: Using deep learning for image-based plant disease detection (2016)](https://arxiv.org/pdf/1604.03169.pdf), accessed 2026-11-29
17. [CGIAR: low-cost NPK sensors against laboratory tests](https://cgspace.cgiar.org/server/api/core/bitstreams/fe955214-2ee7-490a-9f63-1d5a7fa09f96/content), accessed 2026-11-29
18. [Frontiers in Plant Science: Nuru field accuracy against extension agents (2020)](https://www.frontiersin.org/articles/10.3389/fpls.2020.590889/full), accessed 2026-11-29
19. [MDPI Water: wireless alternate wetting and drying in rice (2022)](https://mdpi.com/2073-4441/14/24/4128), accessed 2026-11-29
20. [Translational Animal Science: low-cost LoRa livestock sensor (2021)](https://academic.oup.com/tas/article/5/2/txab010/6119691), accessed 2026-11-29
21. [Mongabay: Nepal tests AI against crop-raiding macaques (Jul 2026)](https://news.mongabay.com/2026/07/monkey-vs-machine-nepal-tests-ai-to-fight-crop-raiding-macaques/), accessed 2026-11-29
22. [RikMakersHub: Pulse Sentinel bill of materials](https://rikmakershub.github.io/RikAgriculture-Pro/sentinel.html), accessed 2026-11-29
23. [MDPI Machines: ESP32-CAM add-on for pheromone traps (2022)](https://mdpi.com/2075-1702/10/1/52), accessed 2026-11-29
24. [Hackaday: MIT Open Agriculture Initiative shut down](https://hackaday.com/2020/05/21/open-agriculture-initiative-shuttered-amid-scandal), accessed 2026-11-29
