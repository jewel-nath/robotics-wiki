---
type: application
name: Desktop pets and focus companions
summary: Screen-face desk pets, small companion robots, ESP32 LLM voice assistants and focus gadgets (pomodoro timers, time trackers, task displays) - what exists, why most companion robots died, the gaps, and ESP-MiniPet project ideas in three budget tiers, with Bangladesh parts prices.
tags: [desktop-pet, companion-robot, esp32, esp32-s3, xiaozhi, llm, voice-assistant, pomodoro, time-tracking, task-list, productivity, focus, round-display, tamagotchi, freelancer, student, bangladesh, showcase]
scope: Desktop and pocket companion devices - screen-face pets, desk robots, ESP32 LLM voice assistants and focus gadgets - with Bangladesh's numbers first; education robots get their own page; children's AI toys appear only for their safety lessons; ideas are focus aids, never mental-health or medical devices.
segments: [desk-robots, screen-pets, keyring-and-car-pets, llm-voice, pomodoro, time-tracking, task-displays, study-and-freelance]
counts: {products: 29, projects: 22, ideas: 10}
related: [stack-chan, coglet, sesame, espressif-esp32-s3, esp-idf, arduino, freertos, platformio, choose-an-mcu-and-firmware-stack, choose-a-desk-pet-board-and-parts, cost-and-price-a-desk-pet-in-bangladesh]
evidence: researched
last_verified: 2026-11-29
sources:
  - {url: "https://github.com/78/xiaozhi-esp32", title: "xiaozhi-esp32 repository and README", accessed: 2026-11-29}
  - {url: "https://github.com/xinnan-tech/xiaozhi-esp32-server", title: "xiaozhi-esp32-server repository", accessed: 2026-11-29}
  - {url: "https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/benchmark/README.html", title: "ESP-SR benchmark on ESP32-S3", accessed: 2026-11-29}
  - {url: "https://arxiv.org/pdf/2105.09148", title: "Online Labour Index 2020 paper", accessed: 2026-11-29}
  - {url: "https://support.upwork.com/hc/en-us/articles/211068288", title: "Upwork Help: Hourly Payment Protection", accessed: 2026-11-29}
  - {url: "https://ijere.iaescore.com/index.php/IJERE/article/view/34651", title: "Hossain et al. 2025: smartphone use among Bangladeshi undergraduates", accessed: 2026-11-29}
  - {url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8663732/", title: "Islam et al. 2021: sleep and problematic internet use among students", accessed: 2026-11-29}
  - {url: "https://en.prothomalo.com/youth/education/r6tkmcmv9o", title: "Prothom Alo: HSC 2025 results", accessed: 2026-11-29}
  - {url: "https://www.universityofcalifornia.edu/news/how-sharpen-your-attention-and-meet-your-goals-2024", title: "UC Newsroom: Gloria Mark on attention (2024)", accessed: 2026-11-29}
  - {url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC12292963/", title: "Smits, Wenzel and de Bruin 2025: Pomodoro, Flowtime and self-regulated breaks", accessed: 2026-11-29}
  - {url: "https://arxiv.org/abs/2401.06289", title: "O'Connell et al. 2024: robot schoolwork companion for students with ADHD", accessed: 2026-11-29}
  - {url: "https://terpconnect.umd.edu/~choe/download/CHI-2016-Kim-TimeAware.pdf", title: "Kim et al., CHI 2016: TimeAware", accessed: 2026-11-29}
  - {url: "https://eu.36kr.com/en/p/3589547973394439", title: "36Kr: xiaozhi boxes and plush AI toys (2025)", accessed: 2026-11-29}
  - {url: "https://www.caixinglobal.com/2026-01-08/in-depth-chinas-ai-toy-story-102401645.html", title: "Caixin: China's AI toy story (2026)", accessed: 2026-11-29}
  - {url: "https://www.bandainamco.co.jp/en/ir/library/newsletter82_special.html", title: "Bandai Namco IR: 100 million Tamagotchi", accessed: 2026-11-29}
  - {url: "https://techcrunch.com/2019/04/29/cozmo-maker-anki-is-shutting-its-doors/", title: "TechCrunch: Anki shuts down (2019)", accessed: 2026-11-29}
  - {url: "https://gizmodo.com/moxies-799-robot-companion-for-children-is-going-to-die-2000536581", title: "Gizmodo: Moxie shuts down (2024)", accessed: 2026-11-29}
  - {url: "https://techcrunch.com/2025/02/18/humanes-ai-pin-is-dead-as-hp-buys-startups-assets-for-116m", title: "TechCrunch: Humane AI Pin is dead (2025)", accessed: 2026-11-29}
  - {url: "https://www.cnx-software.com/2026/01/13/m5stack-stackchan-is-a-cute-open-source-ai-desktop-robot/", title: "CNX Software: M5Stack StackChan (2026)", accessed: 2026-11-29}
  - {url: "https://www.cnx-software.com/2025/09/26/espressif-echoear-esp32-s3-voice-controlled-ai-chatbot-with-circular-touchscreen-and-mic-array/", title: "CNX Software: Espressif EchoEar (2025)", accessed: 2026-11-29}
  - {url: "https://www.waveshare.com/esp32-s3-touch-amoled-1.75.htm", title: "Waveshare ESP32-S3-Touch-AMOLED-1.75", accessed: 2026-11-29}
---

# Desktop pets and focus companions

Screen-face desk pets, companion robots, ESP32 voice assistants that talk through an LLM, and
focus gadgets: the research behind **ESP-MiniPet**, an ESP32 pet for focus, time and tasks.
Prices keep their source's currency and year. Researched on 2026-11-29; "(search summary)" marks
a figure from a search summary of a page that refused fetching, and "a rival's blog" marks the
Loona maker's claims about other products. Ideas are focus aids, never mental-health devices.

## Short answer

- **The viral parts are already open and cheap.** xiaozhi-esp32 (MIT, 33,975 stars, 138
  supported boards) turns an ESP32-S3 board into an LLM voice pet, and its server gives personal
  users Qwen's realtime voice model free [1]. Shenzhen sells finished boxes for 79 yuan [13], and
  Daraz a ready kit for BDT 3,703 (parts table). A talking ESP32 face alone will not stand out.
- **Nobody has shown a pet that changes real focus and proves it.** The novelty of AI toys fades
  fast [14]. The best study companion so far reported who kept using it, not what got done [11].
- **≤ $100, the main pick: the ESP-MiniPet focus companion** (a working name): a round screen
  face, an adjustable pomodoro, time tracking by flipping the pet, today's tasks, a mood that
  follows finished sessions, push-to-talk voice (English first) and a web dashboard that holds
  every report. Local parts cost about BDT 3,250, or BDT 3,703 for a ready xiaozhi kit, before
  the PCB and case.
- **Other ≤ $100 ideas:** a freelancer session logger, a phone-jail pet, a study-partner pair, a
  Bangla exam-season buddy, a keyring pet.
- **≤ $500:** a StackChan-class robot that notices when you leave; a 10-unit kit for a two-week
  user study; an offline voice server, so the pet survives without the cloud.
- **≤ $1,500:** a 30-unit pilot with a custom PCB and case, ready for crowdfunding.
- **For every idea:** day-7 and day-14 retention from real users; adjustable intervals, since
  fixed 25/5 pomodoros showed no productivity gain [10]; rewards for finished work, not for time
  with the pet; works offline, with no subscription; push-to-talk, not always listening.
- **Not as the main idea:** an ESP32 pomodoro timer, an OLED-eyes desk pet, a talking emoji face,
  a weather or pixel clock, a camera robot that catches phone pickups (Curie exists).

## Problems

| Problem | Scale | Who suffers |
|---|---|---|
| Freelancers sell time that must be tracked | Bangladesh supplied 15% of the world's online freelance labour in 2021, up from 10% in 2017 [4]; about 650,000 registered freelancers (search summary, [WEF](https://www.weforum.org/stories/all/how-the-digital-economy-is-shaping-a-new-bangladesh/)); Upwork pays protected hourly money only for time logged in its desktop app [5], and Fiverr wants a description or report for each session (search summary, [Fiverr](https://help.fiverr.com/hc/en-us/articles/27516246556945-Hourly-work-for-freelancers)) | Bangladeshi freelancers; a desk device can remind and log, not replace Upwork's tracker |
| Phones eat study time and sleep | 29.1% of 615 undergraduates at seven universities were smartphone-addicted [6]; 54% of 400 students had problematic internet use and 48.5% slept poorly [7] | University students |
| Exam pressure | 1,251,111 sat HSC 2025; 58.83% passed [8], the lowest rate in 21 years (search summary, [Dhaka Tribune](https://www.dhakatribune.com/bangladesh/education/394161/hsc-pass-rate-falls-to-58.83%25-lowest-in-21-years)); 4.82M students in public universities in 2023 ([Prothom Alo](https://en.prothomalo.com/youth/education/6pij7mhk3g)) | HSC and admission candidates |
| Fragmented attention | Average attention on one screen fell to 47 seconds from about 150 in 2003–04 [9]; interrupted work is resumed after 23 min 15 s on average ([Gallup](https://news.gallup.com/businessjournal/23146/too-many-interruptions-work.aspx)) | Anyone doing deep work at a computer |
| Procrastination and ADHD | 15–20% of adults are chronic procrastinators ([ScienceDaily](https://www.sciencedaily.com/releases/2007/01/070110090851.htm)); adult ADHD 2.58% persistent, 6.76% symptomatic ([Song et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC7916320/)); Bangladesh's rate is unknown | Students and self-employed workers |
| Working alone | 23% of 3,000 remote workers name loneliness as a struggle ([Buffer](https://buffer.com/resources/insights-2023-state-of-remote-work/)); about 24% of people in low-income countries are lonely (search summary, [WHO](https://www.who.int/news-room/questions-and-answers/item/social-connection)) | Freelancers at home; students away from family |

## Existing products

| Name | Maker (country) | Problem | Robotics | AI | IoT | Price | Status |
|---|---|---|---|---|---|---|---|
| Cozmo and Vector | Anki (US) | Desk companion with a personality | Tracks, lift arm, head | Vision; cloud voice | Wi-Fi, cloud | unknown | Defunct 2019 after 1.5M robots sold [16] |
| Vector 2.0 | Digital Dream Labs (US) | Revived Vector | Same | Cloud voice, ChatGPT link | Paid cloud | $399.99 plus a subscription, 2022 ([Robotics247](https://www.robotics247.com/article/digital_dream_labs_ships_upgraded_vector_2_0_social_robot)) | Active after "years of prolonged downtime" ([TechTimes](https://www.techtimes.com/articles/316086/20260422/anki-back-this-time-timing-might-actually-right.htm)) |
| EMO | Living.ai (unknown) | Expressive desk pet | Legs, head, charging skateboard | 1.2 TOPS on device, face ID, ChatGPT ([Hackster](https://www.hackster.io/news/living-ai-s-emo-pet-uses-1-2-tops-of-neural-compute-performance-to-liven-up-your-desk-cc42a5372c04)) | Wi-Fi, app | $129 on Kickstarter, c. 2020 (same source); $279, 2025, a rival's blog (search summary) | Active |
| Eilik, Eiliko | Energize Lab (CN) | Small emotional companion | Servo head and arms, touch | Scripted emotions | App | $139.99, 2025 (search summary); Eiliko from $59.90 ([Notebookcheck](https://www.notebookcheck.net/Eiliko-pre-orders-go-live-Energize-Lab-s-next-gen-AI-charm-bot-starts-at-59-90.1125100.0.html)) | Active; Eiliko raised $380K+ ([PR Newswire](https://www.prnewswire.com/news-releases/kickstarter-sensation-energize-labs-ai-charm-bot-eiliko-hits-3800-of-goal-and-380k-in-funding-with-support-from-over-3-000-backers-302531049.html)) |
| Loona | KEYi Tech (CN) | Pet-like home robot | Wheels, ears, screen face | ChatGPT chat, gestures | Wi-Fi, app | $449, 2022 ([TechCrunch](https://techcrunch.com/2022/09/15/ankis-spiritual-successor-hits-kickstarter-with-some-impressive-moves)) | Active |
| LOOI | TangibleFuture (US, CN) | Turns a phone into a desk robot | Tracked base, phone tilt | The phone's ChatGPT ([Hackster](https://www.hackster.io/news/tangiblefuture-s-looi-turns-smartphones-into-ambulatory-companion-robots-with-chatgpt-support-fddc772c62b2)) | BLE | From $129 on Kickstarter, 2024 | Active; $518,838 from 3,578 backers (search summary, [Kicktraq](https://www.kicktraq.com/projects/tangiblefuture/looi-robot-turn-your-smartphone-into-a-desktop-robot/)) |
| Moflin | Casio (JP) | Comfort pet for lonely adults | Wriggles; no face | Learned "personality" | App | $429, 2025 ([Betanews](https://betanews.com/2025/09/17/after-selling-out-in-japan-casios-429-moflin-ai-pet-launches-in-us-and-uk/)) | Active |
| LOVOT 3.0 | Groove X (JP) | A robot to be loved | Wheels, arms, eye screens | On-device sensing | Wi-Fi, monthly plan | ¥577,500 plus ¥9,900 a month and up, 2024 ([PC Watch](https://pc.watch.impress.co.jp/docs/news/1596287.html)) | Active; stops moving if the plan ends ([FAQ](https://lovot.life/en/faq)) |
| Moxie | Embodied (US) | Social learning for children | Head, arms, screen face | Cloud LLM | Cloud, subscription | $799 [17] | Defunct Dec 2024, no refunds [17] |
| Jibo | Jibo (US) | Family social robot | Turning body, screen face | Cloud voice | Cloud | $899, 2017 ([Robot Report](https://www.therobotreport.com/jibo-social-robot-on-sale-for-899/)) | Defunct 2019, servers off ([Engadget](https://www.engadget.com/2019-03-04-social-robot-jibo-shutting-down-message.html)) |
| Dasai Mochi | Dasai (unknown) | Cute face for a car dashboard or desk | — | — (pre-made animations) | USB power | About $49, Gen 2 (search summary, [Resell Calendar](https://resellcalendar.com/items/dasai-mochi-generation-2/)) | Active; sold out 10 minutes after release (same source) |
| Xiaozhi AI boxes and keyrings | Many Shenzhen sellers (CN) | Cheap talking companion | — | Cloud LLM through xiaozhi [1] | Wi-Fi or 4G | 79 yuan Wi-Fi, 143 yuan 4G, 2025 [13] | Active; devices grew by 100,000 in two months of 2025, mostly DIY ([ifeng](https://tech.ifeng.com/c/8iNtipsXarA)) |
| Plush AI toys | Robopoet (Fuzozo), Haivivi (BubblePal), Huawei (CN) | Emotional companion | — | Cloud LLM | Wi-Fi, app | 399 yuan, 2025 [13] | Active; Fuzozo 20,000+ a month [13]; BubblePal 250,000+ by Aug 2024 [14] |
| Tamagotchi Uni, Paradise | Bandai (JP) | Pocket virtual pet | — | — | Uni Wi-Fi; Paradise docks | Paradise $44.99, 2025 ([Notebookcheck](https://www.notebookcheck.net/Tamagotchi-Paradise-zooms-from-space-to-microscopic-cells-with-digital-crown-and-costs-45.1022846.0.html)) | Active; 100M shipped, 1996–2025 [15] |
| GeekMagic SmallTV | GeekMagic (CN) | Tiny weather, clock and photo cube | — | — | Wi-Fi, ESP8266 or ESP32 | $7.77, 2026 ([Notebookcheck](https://www.notebookcheck.net/This-smart-display-with-WiFi-costs-just-8.1315631.0.html)) | Active; reflashed with ESPHome |
| StackChan kit | M5Stack (CN) | Open desk robot | Two servos | AI agent on a CoreS3 | Wi-Fi, BLE, app | $99, 2026 [19] | Active; HK$3.58M from 4,142 backers, about US$0.46M; the "$" on BackerKit is Hong Kong dollars (search summary, [Kicktraq](https://www.kicktraq.com/projects/m5stack/stackchan-the-first-co-created-open-source-ai-desktop-robot/)) |
| ESP32-S3-BOX-3 | Espressif (CN) | Voice and AI dev kit | — | Offline wake word; cloud LLM demos | Wi-Fi, BLE | BOX-3B $47.50 (search summary, [Adafruit](https://www.adafruit.com/product/5883)) | Active |
| EchoEar | Espressif (CN) | Reference AI chatbot, round touch screen | — | Local wake word; Xiaozhi, OpenAI, Gemini | Wi-Fi, BLE | About $40, 2025 [20] | Active |
| Baksho | Handmade maker (BD) | Interactive desk toy | — (motion sensor, vibration) | — (36 scripted expressions, mood memory) | None; Wi-Fi "being added" | Tk 1,990, Tk 2,490 regular, 2026 ([Baksho](https://baksho.tech/shop)) | Active; made to order in about 10 days; 53 × 44 × 61.6 mm, 128×64 OLED, pomodoro and games |
| Home Assistant Voice PE | Nabu Casa (unknown) | Private, local voice assistant | — | Local or cloud speech; XMOS audio chip | Wi-Fi; needs an HA server | $69, 2026 ([Home Assistant](https://www.home-assistant.io/voice-pe/)) | Active; open firmware |
| Rabbit R1 | Rabbit (US) | Pocket AI agent | — | Cloud LLM | Wi-Fi, 4G | $199, 2024 | 100,000+ sold; about 5,000 used daily, Sept 2024 ([9to5Google](https://9to5google.com/2024/09/26/rabbit-5000-people-use-the-r1-daily/)) |
| Humane AI Pin | Humane (US) | Screenless AI wearable | — | Cloud LLM | Cellular | $699 plus $24 a month, 2024 ([Engadget](https://www.engadget.com/ai/people-are-returning-humane-ai-pins-faster-than-the-company-can-sell-them-191523105.html)) | Defunct; every Pin stopped working on 2025-02-28 [18] |
| Ticktime Cube | Ticktime (unknown) | Flip-to-start pomodoro | — | — | Some models have an app | MSRP $59 (search summary) | Crowdfunding totals unconfirmed; sources conflict ([Indiegogo](https://indiegogo.com/projects/ticktime-cube-flip-to-start-the-countdown)) |
| Timeular, now EARLY | EARLY (AT) | Flip an 8-sided die to log time | — | — | BLE, app, cloud | Software from $9 a user a month (search summary) | Active; renamed in 2025 ([EARLY](https://early.app/blog/timeular-is-now-early/)) |
| TimeFlip2 | TimeFlip (PL) | Time-tracking cube | — | — | BLE, app | $59.99, no subscription (search summary, [RobotShop](https://www.robotshop.com/products/timeflip-timeflip2-smart-time-tracker-bluetooth)) | On sale |
| Ulanzi TC001 | Ulanzi (CN) | Pixel clock and notifier | — | — | Wi-Fi, ESP32 | $45.99 on sale (search summary); ৳5,800, 2026 ([Ultratech](https://www.ultratech.com.bd/ulanzi-tc001-smart-pixel-clock)) | Active |
| TRMNL | TRMNL (unknown) | E-ink dashboard for calendar and tasks | — | — | Wi-Fi; open firmware | $139 ([Liliputing](https://liliputing.com/trmnl-is-a-139-wifi-enabled-e-ink-display-with-open-source-firmware-you-can-also-make-one-from-a-jailbroken-kindle/)) | Active; 50,000+ shipped, a vendor claim (search summary) |
| Tidbyt | Tidbyt (US) | LED display for calendar and transit | — | — | Wi-Fi, cloud | $199, 2023 ([Notebookcheck](https://www.notebookcheck.net/Tidbyt-Gen-2-customizable-smart-display-now-crowdfunding-with-discount.760038.0.html)) | Hardware ended 2025; owners self-host ([Hackaday](https://hackaday.com/2025/03/29/open-source-framework-aims-to-keep-tidbyt-afloat)) |
| Tuki, Toka Pair | Jamai Bou Electronics (BD) | Gift bot that sends hearts between partners | — (head-pat sensor) | — | Wi-Fi; phone web page, no app | Tk 2,999 launch, Tk 3,500 regular; Tk 6,500 a pair, 2026 ([Jamai Bou](https://jamaibouelectronics.com/)) | Active; handmade in Dhaka; queue full on 2026-11-29 |

## Open, student and maker projects

| Name | Who (country) | Problem | Robotics | AI | IoT | Cost | Licence |
|---|---|---|---|---|---|---|---|
| xiaozhi-esp32 | "78" and contributors (CN) | LLM voice chatbot firmware for ESP32 boards | On-device MCP tools drive servos, LEDs and GPIO | Streaming voice; Qwen, DeepSeek; offline wake word | Wi-Fi or 4G; WebSocket or MQTT+UDP; 138 boards | Free; Qwen realtime free on xiaozhi.me for personal users | MIT; 33,975 stars [1] |
| xiaozhi-esp32-server | xinnan-tech (CN) | Self-hosted backend for xiaozhi | — | Pluggable ASR, LLM and TTS; local options | WebSocket, MQTT+UDP, MCP | Free starter set; cloud APIs billed; not security-reviewed [2] | MIT; 11,450 stars [2] |
| openai-realtime-embedded | OpenAI (US) | OpenAI Realtime over WebRTC on ESP32 | — | Speech to speech | WebRTC | API billed | MIT; 1,581 stars ([GitHub](https://github.com/openai/openai-realtime-embedded)) |
| ElatoAI | akdeb (unknown) | Realtime voice companions on ESP32-S3 | — | OpenAI Realtime, Gemini Live, Grok, ElevenLabs | WebSockets to Deno or Cloudflare | Provider keys billed | MIT; 2,126 stars ([GitHub](https://github.com/akdeb/ElatoAI)) |
| ESP-SR | Espressif (CN) | Wake word, echo cancellation, offline commands | — | WakeNet; MultiNet, up to 300 Chinese or English commands | — | Free | MIT, Espressif chips only; 1,593 stars ([GitHub](https://github.com/espressif/esp-sr)) |
| Willow | HeyWillow (unknown) | Self-hosted smart speaker | — | On-device wake word and 400 commands; local server | Wi-Fi, ESP32-S3-BOX | About $50 of hardware ([Willow](https://heywillow.io/)) | Apache-2.0; 3,148 stars ([GitHub](https://github.com/HeyWillow/willow)) |
| Stack-chan | Shinya Ishikawa and community | Open "super-kawaii" M5Stack robot | Pan-tilt head on two servos | ChatGPT voice through AI_StackChan2 | Wi-Fi, BLE | $99 as the M5Stack kit [19] | Apache-2.0; 1,913 stars ([GitHub](https://github.com/stack-chan/stack-chan)) |
| Coglet | Will Cogley | Animatronic desk companion | Nine servos, camera in the eye | Voice AI | Dual-MCU board | $189.38 kit, 2026 ([NM Robots](https://nmrobots.com/products/coglet-2)) | CC BY-NC 4.0 and MIT; 448 stars ([GitHub](https://github.com/will-cogley/Coglet)) |
| ElectronBot | Peng Zhihui (CN) | EVE-style robot showing video on a round screen | Six joints, modified servos | — | USB to a PC | Nylon prints 200–300 yuan | GPL-3.0; 9,620 stars ([GitHub](https://github.com/peng-zhihui/ElectronBot)) |
| ESP-SparkBot | Espressif (CN) | Low-cost LLM desk robot reference | Optional tracked base (search summary) | Local speech, face detection, LLM chat | Wi-Fi | unknown | Software open; licence not checked ([Espressif](https://developer.espressif.com/blog/2025/04/esp32-s3-sparkbot/)) |
| Sesame | Dorian Todd | Expressive mini quadruped | Eight MG90 servos, OLED face | Voice through a companion app | ESP32 | $50–60 | Apache-2.0; 5,196 stars ([GitHub](https://github.com/dorianborian/sesame-robot)) |
| RoboEyes | FluxGarage | Animated robot eyes on OLEDs | Face only | — | — | Free | GPL-3.0; 985 stars ([GitHub](https://github.com/FluxGarage/RoboEyes)) |
| esp32-eyes | playfultechnology | Cozmo-style eyes, 18 emotions drawn in code | Face only | — | — | Free | GPL-3.0; 401 stars ([GitHub](https://github.com/playfultechnology/esp32-eyes)) |
| Clawd Mochi | yousifamanuel | Offline desk face run from a phone | Face only, ESP32-C3 and 1.54" screen | — ("no cloud") | Wi-Fi hotspot web page | About $6–8 | MIT code, CC BY-NC-SA models; 799 stars ([GitHub](https://github.com/yousifamanuel/clawd-mochi)) |
| ArduinoGotchi | GaryZ88 | Tamagotchi emulator on an Arduino UNO | — | — | — | You must supply the ROM (copyright) | GPL-2.0; 257 stars ([GitHub](https://github.com/GaryZ88/ArduinoGotchi)) |
| Doomscroll AI pet | Brenpoly | Pet falls sick when phone screen time passes a limit | — | Offline LLM, Whisper and Piper on an Android phone | ESP32-S3 touch board, BLE | Not stated | Not stated ([CircuitDigest](https://circuitdigest.com/news/esp32-based-ai-pet-gets-sick-if-you-doomscroll-while-android-handles-local-llms-stt-and-tts-offline)) |
| Curie | akramokram | Desk focus robot for ADHD | unknown | Camera catches phone pickups and absence; pomodoro; focus stats | Arduino UNO Q | unknown | unknown; a reported Hackster prize is unconfirmed ([README](https://raw.githubusercontent.com/akramokram/Curie/main/README.md)) |
| USC schoolwork companion | O'Connell, Matarić et al. (US) | Study companion for students with ADHD symptoms | Socially assistive robot | Dialogue | — | — | Research; 10 of 11 students kept using it in week two [11] |
| AWTRIX 3 and NG | Blueforcer | Notification firmware for pixel clocks | — | — | HTTP, MQTT, Home Assistant | Runs on the Ulanzi TC001 | Non-commercial (CC BY-NC-SA, PolyForm NC); 2,342 stars ([GitHub](https://github.com/Blueforcer/awtrix-ng)) |
| FlipBuddy | Ponderly Robotics | Flip-to-track time cube | — | MCP tools for AI agents, paid tiers | ESP32-S3, IMU, LEDs; web dashboard | Not stated | MIT firmware, CC BY-NC-SA models ([Hackaday.io](https://hackaday.io/project/206337-flipbuddy-open-source-flip-to-track-desk-cube)) |
| pomodoro-timer-dial | sfrechette | Pomodoro on the M5Stack Dial | — | — | — | Dial $34.90 (search summary) | MIT; 15 stars ([GitHub](https://github.com/sfrechette/pomodoro-timer-dial)) |
| ESPTeamsPresence | toblum | Busy light that mirrors Teams presence | — | — | ESP32 and NeoPixels | unknown | MPL-2.0; 162 stars ([GitHub](https://github.com/toblum/ESPTeamsPresence)) |

**Pages:** [Stack-chan](../robots/stack-chan.md), [Coglet](../robots/coglet.md) and
[Sesame](../robots/sesame.md) are written. xiaozhi-esp32 (with its server), ESP-SR and RoboEyes
earn tool pages, and ElectronBot a robot card; none is written yet. **Not found:** an open
"body doubling" device, or a Bangladeshi open ESP32 LLM pet.

## Competitions

| Competition | Task | Recent winners and what set them apart |
|---|---|---|
| InnoVers Bangladesh (BUET) | Innovation expo plus robotics events | 2025: 45 university projects shown; the top three won the Shaheed Tanvin Innovation Award ([Digibanglatech](https://digibanglatech.news/159491)) |
| Bangladesh Innovation Fair | National exhibition, Ministry of Science and Technology | 2026: 10 innovations got Tk 100,000 each toward a product (search summary, [BSS](https://www.bssnews.net/news/424853/print)) |
| Bangladesh ICT and Innovation Awards | Project awards, students included | 2026: 355 projects, 44 honoured (search summary, [Dhaka Tribune](https://www.dhakatribune.com/bangladesh/education/422091/ulab-wins-4-awards-at-bangladesh-ict-and)) |
| University fests | Project showcases | DU Robotronics Fest 2025, TechTron at UAP, IUB RIoT ([Daily Star](https://www.thedailystar.net/campus/noticeboard/news/creativity-and-innovation-take-centre-stage-riot-6th-national-creative-challenge-iub-3800651)) |
| M5Stack Global Innovation Contest | Builds on M5Stack ESP32 hardware | 2026: 255 entries; everyday winners were narrow tools such as a talk timer with a countdown ring; no desk pet or pomodoro won ([M5Stack](https://shop.m5stack.com/blogs/blog/10-award-winning-m5stack-life-hacks-from-the-global-innovation-contest-2026)) |
| Hackaday themed contests | Short themed builds | 2025 Pet Hacks: judges praised a cat door that "packs more tech than strictly necessary" and clear build instructions ([Hackaday](https://hackaday.com/2025/06/24/announcing-the-2025-pet-hacks-winners)); the Hackaday Prize ended after 2023 |
| James Dyson Award | Design that solves a problem | Bangladesh is not on the list of 28 eligible countries and regions ([terms](https://authoring.jamesdysonaward.org/terms-and-conditions)) |
| WRO Future Innovators | Robot solution on a season theme | In Bangladesh, 2026 categories are school ages only, 8–15 (search summary, [WROBd](https://wrobd.org/wp-content/uploads/2026/07/National_Rulebook_FI_WROBd_2026.pdf)) |

## Crowded and thin

- **Crowded:** talking ESP32 faces (xiaozhi supports 138 boards [1], and Chinese platforms sell
  assembled units [13]); OLED-eye desk pets with petting sensors
  ([Hackster](https://www.hackster.io/yekta1/another-desk-pet-project-2e3d8d), search summary);
  ESP32 pomodoro timers and desk hubs ([Hackaday](https://hackaday.com/tag/pomodoro-timer), search
  summary); pixel and weather clocks; plush AI toys in China, commoditised by cheap products [14].
- **Thin:** pets that follow finished work (gap 1), measured outcomes (gap 2), Bangla voice (gap 3),
  body doubling (gap 4), freelancer logs (gap 5), offline-first voice, privacy for teenagers (gap 8).

## What works and what failed

**Failed:**

1. **Hardware sales did not pay for ongoing software.** Anki sold 1.5M robots and raised about
   $182M, yet shut in 2019 [16].
2. **A cloud-only brain dies with the company:** Jibo in 2019
   ([Engadget](https://www.engadget.com/2019-03-04-social-robot-jibo-shutting-down-message.html)),
   Moxie in Dec 2024 with no refunds [17], and every Humane Pin on 2025-02-28 [18].
3. **Hype is not daily use.** Rabbit sold over 100,000 R1s, but about 5,000 were used daily
   ([9to5Google](https://9to5google.com/2024/09/26/rabbit-5000-people-use-the-r1-daily/)).
4. **Hostage subscriptions and stranded hardware.** A LOVOT stops moving when its plan ends
   ([FAQ](https://lovot.life/en/faq)); Tidbyt owners self-host since its team left
   ([Hackaday](https://hackaday.com/2025/03/29/open-source-framework-aims-to-keep-tidbyt-afloat)).
5. **Novelty fades.** AI toys show "rapid novelty loss" after the first weeks [14]; ratings of 70
   robots in homes dipped before recovering
   ([de Graaf et al.](https://research-portal.uu.nl/en/publications/long-term-evaluation-of-a-social-robot-in-real-homes/));
   the Focus Friend app hit No. 4 free in the US App Store
   ([TechCrunch](https://techcrunch.com/2025/08/18/hank-greens-focus-friend-app-is-climbing-the-app-store-charts-and-its-extremely-cute))
   and was No. 48 two weeks after its peak (search summary, [Appfigures](https://appfigures.com/resources/insights/20250905/amp?f=1)).
6. **Rewards and rigid timers backfire.** All 45 Habitica users in a field study had some
   counterproductive effects, such as farming rewards (search summary,
   [LMU](https://epub.ub.uni-muenchen.de/77668)); fixed 25/5 pomodoros raised fatigue faster with
   no productivity gain (n = 94) [10].

**Works:**

1. **Cheap, offline and long-lived.** Bandai has shipped 100M Tamagotchis [15]; the $45 Paradise
   drew over 400% of the previous model's pre-orders ([gamebiz](https://gamebiz.jp/news/408806)).
2. **A low price and a face that reads at a glance:** Dasai Mochi sold out in 10 minutes, and
   Eilik reports 300K+ users (both search summaries). Moflin is hardly smarter than a Furby, yet
   gave a reviewer a month of joy ([TechCrunch](https://techcrunch.com/2025/10/21/i-spent-a-month-living-with-a-430-ai-pet-the-casio-moflin/)).
3. **People back $60–170 desk gadgets:** StackChan raised about US$0.46M, LOOI $519K, Eiliko $380K+.
4. **Open firmware keeps devices alive:** OpenMoxie
   ([PIRG](https://pirg.org/articles/moxie-robot-open-source/)), wire-pod for Vector, Tronbyt for
   Tidbyt, and TRMNL's open firmware.
5. **A robot keeps study use going.** 10 of 11 students chose the robot over a computer system in
   week two [11]; a goal-reminder robot raised willingness to use it again
   ([arXiv](https://arxiv.org/abs/2510.23860)).
6. **An ambient time display helps, at a cost:** in TimeAware only showing distracting time raised
   productivity, and that group reported more stress [12].

**The hits share** a price under about $150, no subscription for core behaviour, a character that
lives on the device, an expressive face or touch reactions, and collectable drops.

## Gaps

1. **No pet ties its mood to finished work and measures the effect:** the USC study had no
   productivity measure [11], and Curie has no published results.
2. **No trial of a physical timer against a phone app** was found, though blocking mobile internet
   for two weeks improved attention in a 467-person trial ([PNAS Nexus](https://academic.oup.com/pnasnexus/article/4/2/pgaf017/8016017)).
3. **No Bangla in open voice stacks:** ESP-SR's commands are Chinese or English, and its wake
   words cover eight languages, none of them Bangla ([ESP-SR](https://github.com/espressif/esp-sr)).
4. **No open body-doubling device**, though 23% of remote workers name loneliness (Problems).
5. **No hardware session logger for freelancers;** Upwork protects only its own app's time [5].
6. **No measured battery runtime for ESP32 voice pets;** one user estimated about an hour on an
   Atom Echo base (search summary, [HA forum](https://community.home-assistant.io/t/battery-life-experiences-m5stack-atom-echo-tailbat/956537)),
   and moving pets such as EMO run 2–4 hours of play, by a rival's blog (search summary).
7. **Imported pets are scarce and marked up:** an unbranded "Eilik" is ৳38,520 on Daraz, about
   twice its US price ([Daraz](https://www.daraz.com.bd/products/eilik-smart-robot-pet-toy-ai-emotional-intelligent-companion-pets-robot-touch-intractive-desktop-toys-children-adult-fun-gifts-i454017674.html)), against a few thousand taka of local parts.
8. **Safe AI for young users:** AI toy guardrails "can break down entirely"
   ([PIRG](https://pirg.org/edfund/resources/trouble-in-toyland-2025-a-i-bots-and-toxics-represent-hidden-dangers/)),
   and Bangladesh's 2025 data ordinance needs guardian consent for children's data and bans
   profiling minors ([Daily Star](https://www.thedailystar.net/tech-startup/news/bangladeshs-personal-data-protection-ordinance-2025-key-takeaways-4015401)).

## Project ideas

Tier is a design target, not a price: price the parts list before buying.

| Idea | Problem | Robotics | AI | IoT | Tier | Builds on | Main risk |
|---|---|---|---|---|---|---|---|
| ESP-MiniPet focus companion | 47 s attention [9]; 29.1% of students phone-addicted [6] | Vibration; optional servo ears | Mood from finished sessions; push-to-talk planning ("split this task") | ESP32-S3; tasks synced from Todoist or Google Tasks; web dashboard | ≤ $100 | xiaozhi [1], Ticktime, gaps 1–2 | Novelty fading after week one |
| Freelancer session logger | Bangladesh: 15% of online labour [4] | Flip cube or dial picks the client | Voice memo becomes the session note | Weekly CSV or Sheets report per client | ≤ $100 | TimeFlip2, FlipBuddy; gap 5 | Must not claim to replace Upwork's tracker [5] |
| Phone-jail pet | 54% problematic internet use [7] | Optional servo lid | Learns pickup patterns | Dock senses the phone by weight or IR; logs pickups | ≤ $100 | Doomscroll pet; gap 2 | Users skip the dock; measure it |
| Study-partner pair | 23% of remote workers lonely (Problems) | — | — | Two pets show each other's focus over MQTT | ≤ $100 | Gap 4 | Weak evidence for body doubling; test it |
| Exam-season buddy (Bangla) | HSC 2025 pass rate 58.83% [8] | — | Bangla voice quiz and study-block plan through cloud speech | Syllabus checklist | ≤ $100 | Gap 3 | Bangla speech cost and quality; guardian consent ([PDPO](https://www.thedailystar.net/tech-startup/news/bangladeshs-personal-data-protection-ordinance-2025-key-takeaways-4015401)) |
| Keyring pet | Tamagotchi: 100M shipped [15] | — | Carries the pet and today's streak | ESP32-C3 with a 0.42" OLED (BDT 672, [Daraz](https://www.daraz.com.bd/products/esp32-c3-i551023191.html)); BLE sync with the desk unit | ≤ $100 | Dasai Mochi | Battery; tiny screen |
| StackChan-class focus robot | Same as ESP-MiniPet | Two- or three-servo head nods at finished sessions | On-device presence and away-from-desk detection | CoreS3 or XIAO ESP32S3 Sense | ≤ $500 | [Stack-chan](../robots/stack-chan.md), Curie | Camera privacy; Curie overlap |
| Ten-unit study kit | Gap 1 | — | — | 10 ESP-MiniPets log to one server | ≤ $500 | USC study [11] | Recruiting and consent |
| Offline voice box | Moxie, Jibo and Humane died with their clouds [17][18] | — | Local ASR, LLM and TTS on an old laptop | xiaozhi-esp32-server on the LAN [2] | ≤ $500 | Gap 3 | Bangla local speech; server memory |
| 30-unit pilot | Imported pets cost about 2× in Bangladesh (gap 7) | As the chosen build | As the chosen build | OTA updates, self-host option | ≤ $1,500 | Crowdfunding results above | Radio approval (BTRC) unknown; LiPo safety |

### ESP-MiniPet: features by stage

| Feature | How | Stage |
|---|---|---|
| Face and moods | Eyes drawn in code, RoboEyes-style; mood follows today's finished sessions, never petting time | MVP |
| Pomodoro | Touch to start; 25/5, 50/10 or flow mode, because fixed intervals showed no gain [10]; vibration at the end | MVP |
| Time tracking | Flip or tilt picks the project (IMU), or a dial; daily total always on screen; a stress check, after TimeAware [12] | MVP |
| Tasks | Three to five tasks for today, entered on the pet's web page; later synced from Todoist, Google Tasks or TickTick | MVP, then v2 |
| Companion dashboard | Web app, installable on phones, that holds every report: focus minutes, sessions, tasks, time per project, weekly CSV for freelancers; the pet logs offline and syncs over Wi-Fi | MVP |
| Voice | Push-to-talk, English first: "plan my day", "split this task", "how long on X?"; the LLM (Claude on the maker's own server, or xiaozhi's) calls the pet's tools, such as start-timer and add-task [1] | v2 |
| Bangla | Cloud speech recognition and TTS; no open stack offers it on the device (gap 3) | Later |
| Phone dock | Counts pickups during a session | v3 |
| Principles | Works offline except voice; no subscription; listening light, no stored audio; guardian consent under 18 ([PDPO](https://www.thedailystar.net/tech-startup/news/bangladeshs-personal-data-protection-ordinance-2025-key-takeaways-4015401)); voice limited to planning topics ([PIRG](https://pirg.org/edfund/resources/trouble-in-toyland-2025-a-i-bots-and-toxics-represent-hidden-dangers/)) | All |

**Voice running cost** per hour (30 min of user and 30 min of pet speech, fresh audio only, from
official prices on 2026-11-29): gpt-realtime-2 about $2.88, realtime-mini about $0.90
([OpenAI](https://developers.openai.com/api/docs/pricing)), Gemini Live about $0.69 ([Google](https://aistudio.google.com/docs/pricing)),
Qwen realtime flash about $0.13 at an assumed 25 tokens a second ([Alibaba](https://www.alibabacloud.com/help/en/model-studio/qwen-audio-3-0-realtime-flash)); free on xiaozhi.me [1]. Claude as the text brain between speech-to-text and TTS, at 60 turns of 3,000 input and 150 output tokens an hour: Haiku 5.5 about $0.02, Opus 5.5 about $0.90, before speech and thinking tokens ([Anthropic](https://platform.claude.com/docs/en/about-claude/pricing)).

**Choosing the board.** Wake word plus echo cancellation needs about 1–1.5 MB of PSRAM, and
offline commands 1–4 MB more [3], so pick 8 MB: the Waveshare 1.28" round touch board (BDT 4,299,
[BDTronics](https://www.bdtronics.com/esp32-s3-development-board-with-1-28inch-round-touch-lcd.html))
has 2 MB and no mic. A pet that hears its own voice cuts itself off ([issue #2251](https://github.com/78/xiaozhi-esp32/issues/2251));
an echo-cancelling chip helps, as on the Waveshare AMOLED-1.75 ($29.99–39.99, 8 MB, two mics, ES7210, speaker) [21]. All boards compared: [the desk pet board guide](../guides/choose-a-desk-pet-board-and-parts.md); costs and prices: [the pricing guide](../guides/cost-and-price-a-desk-pet-in-bangladesh.md).

| Part (Bangladesh shops, 2026-11-29) | BDT | Note |
|---|---|---|
| ESP32-S3 N16R8 board | 895–951 ([TechShopBD](https://www.techshopbd.com/product/esp32-s3-devkitc1-n16r8-development-board-dual-usb-type-c), [RoboticsBD](https://store.roboticsbd.com/internet-of-things-iot/4377-esp32-s3-nano-wi-fi-bluetooth-development-board-16mb-flash-8mb-psram-robotics-bangladesh.html)) | 8 MB PSRAM; safe for voice |
| 1.28" GC9A01 round display | 650–952 ([RoboticsBD](https://store.roboticsbd.com/display/3293-ips-lcd-128-240240-rgb-round-display-gc9a01-robotics-bangladesh.html)) | No touch; use a TTP223 pad |
| xiaozhi kit: ESP32-S3 N16R8 and 1.28" LCD | 3,703 ([Daraz](https://www.daraz.com.bd/products/on-sale-deepseek-xiaozhi-ai-voice-chat-robot-esp32-128-inch-lcd-n16r8-development-board-smart-home-assistant-wifi-weather-clock-i1575646145.html)) | Fastest start; no battery or servo |
| INMP441 mic, MAX98357A amp, 3 W speaker | 244–380, 364–450, 255–285 ([TechShopBD](https://www.techshopbd.com/product/inmp441-omnidirectional-microphone-module), [RoboticsBD](https://store.roboticsbd.com/electronics-module/2919-max98357a-i2s-dac-class-d-mono-amplifier-module-robotics-bangladesh.html)) | Keep the speaker away from the mic |
| 500 mAh LiPo and TP4056 charger | 105 and 40 ([RoboticsBD](https://store.roboticsbd.com/chargers-balancer/1822-tp4056-1a-li-ion-lithium-battery-charging-module-with-current-protection-type-c-robotics-bangladesh.html)) | Protected cell, or run on USB only |
| TTP223 touch pad, vibration motor | 48–98, 100–192 ([RoboticsBD](https://store.roboticsbd.com/touch/663-ttp223b-digital-touch-sensor-capacitive-touch-robotics-bangladesh.html)) | |
| SG90 or MG90S servo | 140–155 or 209–350 ([RoboticsBD](https://store.roboticsbd.com/motor/20-servo-motor-micro-sg90-180-degree-rotation-robotics-bangladesh.html)) | For ears or a nodding head |
| One set of the parts above | 3,247 | Without shipping, PCB or case |

### Overdone at showcases

ESP32 pomodoro timers, OLED-eye desk pets, talking ESP32 emoji faces, weather and pixel clocks,
and a camera robot that catches phone pickups (Curie). **Twists that would stand out:** a measured result, from a two-week test with 10–20 classmates or
freelancers (one week on a phone timer, one with the pet, order swapped for half), reporting focus
minutes, phone pickups, a stress question, day-7 and day-14 retention and a usability score; Bangla
voice; a real user, such as HSC candidates or freelancers; privacy designed in; the voice cost per
hour on the poster; and proof that it works with the Wi-Fi off. Construction and testing is a fifth
of the ISEF engineering score (search summary,
[Society for Science](https://www.societyforscience.org/isef/grand-award/criteria/)).

## Sources

1. [xiaozhi-esp32 repository and README](https://github.com/78/xiaozhi-esp32), accessed 2026-11-29
2. [xiaozhi-esp32-server repository](https://github.com/xinnan-tech/xiaozhi-esp32-server), accessed 2026-11-29
3. [ESP-SR benchmark on ESP32-S3](https://docs.espressif.com/projects/esp-sr/en/latest/esp32s3/benchmark/README.html), accessed 2026-11-29
4. [Online Labour Index 2020 paper](https://arxiv.org/pdf/2105.09148), accessed 2026-11-29
5. [Upwork Help: Hourly Payment Protection](https://support.upwork.com/hc/en-us/articles/211068288), accessed 2026-11-29
6. [Hossain et al. 2025: smartphone use among Bangladeshi undergraduates](https://ijere.iaescore.com/index.php/IJERE/article/view/34651), accessed 2026-11-29
7. [Islam et al. 2021: sleep and problematic internet use among students](https://pmc.ncbi.nlm.nih.gov/articles/PMC8663732/), accessed 2026-11-29
8. [Prothom Alo: HSC 2025 results](https://en.prothomalo.com/youth/education/r6tkmcmv9o), accessed 2026-11-29
9. [UC Newsroom: Gloria Mark on attention (2024)](https://www.universityofcalifornia.edu/news/how-sharpen-your-attention-and-meet-your-goals-2024), accessed 2026-11-29
10. [Smits, Wenzel and de Bruin 2025: Pomodoro, Flowtime and self-regulated breaks](https://pmc.ncbi.nlm.nih.gov/articles/PMC12292963/), accessed 2026-11-29
11. [O'Connell et al. 2024: robot schoolwork companion for students with ADHD](https://arxiv.org/abs/2401.06289), accessed 2026-11-29
12. [Kim et al., CHI 2016: TimeAware](https://terpconnect.umd.edu/~choe/download/CHI-2016-Kim-TimeAware.pdf), accessed 2026-11-29
13. [36Kr: xiaozhi boxes and plush AI toys (2025)](https://eu.36kr.com/en/p/3589547973394439), accessed 2026-11-29
14. [Caixin: China's AI toy story (2026)](https://www.caixinglobal.com/2026-01-08/in-depth-chinas-ai-toy-story-102401645.html), accessed 2026-11-29
15. [Bandai Namco IR: 100 million Tamagotchi](https://www.bandainamco.co.jp/en/ir/library/newsletter82_special.html), accessed 2026-11-29
16. [TechCrunch: Anki shuts down (2019)](https://techcrunch.com/2019/04/29/cozmo-maker-anki-is-shutting-its-doors/), accessed 2026-11-29
17. [Gizmodo: Moxie shuts down (2024)](https://gizmodo.com/moxies-799-robot-companion-for-children-is-going-to-die-2000536581), accessed 2026-11-29
18. [TechCrunch: Humane AI Pin is dead (2025)](https://techcrunch.com/2025/02/18/humanes-ai-pin-is-dead-as-hp-buys-startups-assets-for-116m), accessed 2026-11-29
19. [CNX Software: M5Stack StackChan (2026)](https://www.cnx-software.com/2026/01/13/m5stack-stackchan-is-a-cute-open-source-ai-desktop-robot/), accessed 2026-11-29
20. [CNX Software: Espressif EchoEar (2025)](https://www.cnx-software.com/2025/09/26/espressif-echoear-esp32-s3-voice-controlled-ai-chatbot-with-circular-touchscreen-and-mic-array/), accessed 2026-11-29
21. [Waveshare ESP32-S3-Touch-AMOLED-1.75](https://www.waveshare.com/esp32-s3-touch-amoled-1.75.htm), accessed 2026-11-29
