---
type: part
name: Wi-Fi, LoRa and mobile network modules
summary: "Radio parts that carry a robot's data: Wi-Fi cards and USB adapters, LoRa for a few bytes over kilometres, and 4G boards for a robot far from any Wi-Fi. Which one for which job, which band is allowed where, and what the robot must do when the link is gone."
tags: [iot, outdoor, raspberry-pi, middleware]
keywords: [wifi, wi-fi, wi-fi-6e, bluetooth, ax210, awus036axml, alfa, m2, antenna, lora, lorawan, rfm95w, sx1262, sx1276, wio-e5, 868-mhz, 915-mhz, 433-mhz, duty-cycle, lte, 4g, cat-1, cat-4, sim7600, sim7670g, sim-card, modem, telemetry, esp-now, esp32, latency, phone, smartphone, iphone, android, access-point, udp, remote-control]
kind: [wifi-bluetooth, lora, mobile-network]
alternatives: [rc-receiver, espressif-esp32]
evidence: researched
last_verified: 2026-12-28
---

# Wi-Fi, LoRa and mobile network modules

Three radios for three distances: Wi-Fi in the building, LoRa over the fields, the phone network everywhere else. Most boards need none of them: a
[Raspberry Pi](../computers/raspberry-pi.md) and an [ESP32](../microcontrollers/espressif-esp32.md) have Wi-Fi and Bluetooth already.

**None of them may carry the only stop.** Every radio link breaks. The robot must stop by itself when it hears nothing, and have an
[emergency stop](../power/emergency-stop.md) that needs no radio.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Wi-Fi and Bluetooth**

| Model | Maker | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|
| Wi-Fi 6E AX210 (AX210.NGWG.NV) | Intel | 2.8 | 22 × 30 × 2.4 | PCIE, USB, Wi-Fi, bluetooth | [$11](https://www.intel.com/content/www/us/en/products/sku/204836/intel-wifi-6e-ax210-gig/ordering.html), 2026-12-25 | [2026-12-25](https://www.intel.com/content/www/us/en/products/sku/204836/intel-wifi-6e-ax210-gig/specifications.html) | 2.4, 5 and 6 GHz, Linux named by Intel. The price is Intel's list price; shops ask more. Two antennas are bought apart. Made for 0 to 50 °C |
| AWUS036AXML | ALFA Network | — | — | USB C, USB, Wi-Fi | [$69.97](https://store.rokland.com/collections/wi-fi-usb-adapters/products/alfa-awus036axml-802-11ax-wifi-6-1800-mbps-tri-band-wifi-usb-adapter-w-bluetooth), 2026-12-25 | [2026-12-25](https://store.rokland.com/collections/wi-fi-usb-adapters/products/alfa-awus036axml-802-11ax-wifi-6-1800-mbps-tri-band-wifi-usb-adapter-w-bluetooth), a seller's figures | 2.4, 5 and 6 GHz with the MT7921AUN chip, which works on Ubuntu, says the seller. The plugs for the antennas are RP-SMA |

**LoRa**

| Model | Maker | Screen (in) | Pixels | Bit rate (Mbit/s) | Band (MHz) | Logic (V) | Supply (V) | Charges with (mA) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| RFM95W breakout, 868 or 915 MHz (3072) | Adafruit | — | — | — | 868-915 | 3-5 | 3-5 | — | 3.1 | 29 × 25 × 4 | SPI | [$19.95](https://www.adafruit.com/product/3072), 2026-12-25 | [2026-12-25](https://www.adafruit.com/product/3072) | You need two. The program sets the frequency, so set the one that your country allows. The antenna is a piece of wire that you solder on |
| SX1262 868M LoRa HAT | Waveshare | — | — | 0.0024-0.0625 | 850.125-930.125 | 3.3-5 | 5 | — | — | — | UART | [$23.99](https://www.waveshare.com/sx1262-868m-lora-hat.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/sx1262-868m-lora-hat.htm) | You need two. The lowest price of its versions, which differ by antenna and band, 433 and 470 MHz too. No LoRaWAN. Up to 5 km in the open, says the maker |
| Wio-E5 mini | Seeed Studio | — | — | — | 868-915 | — | 3.7-5 | — | — | 50 × 23 | USB C, UART | [$21.90](https://www.seeedstudio.com/LoRa-E5-mini-STM32WLE5JC-p-4869.html), 2026-12-25 | [2026-12-25](https://www.seeedstudio.com/LoRa-E5-mini-STM32WLE5JC-p-4869.html) | Has an STM32 of its own that you can program. Up to 10 km in the open, says the maker |
| LoRaWAN ESP32-S3 board with screen (DFR1195) | DFRobot | 0.96 | 160 × 80 | — | 850-930 | 3.3 | 5 | 300 | — | 73 × 45 | USB C, Wi-Fi, bluetooth, Gravity, I2C, UART | [$18.50](https://www.dfrobot.com/product-2933.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/dfr1195) | You need two. Chips SX1262 and ESP32-S3 with 4 MB of flash. Runs LoRaWAN and Meshtastic too. Set the band that your country allows |

**Mobile network**

| Model | Maker | Bit rate (Mbit/s) | Logic (V) | Supply (V) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|
| SIM7670G LTE Cat-1/GNSS HAT | Waveshare | up to 10 | 3.3 | 5 | 85 × 56.7 | USB, UART | [$44.99](https://www.waveshare.com/sim7670g-lte-cat-1-gnss-hat.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/sim7670g-lte-cat-1-gnss-hat.htm) | 4G only, no 2G or 3G to fall back on. 5 Mbit/s up. Has a GPS receiver and three more USB sockets. Compare its bands with your operator's |
| SIM7600G-H 4G HAT (B) | Waveshare | up to 150 | — | 5 | 65 × 32 | USB | [$111.99](https://www.waveshare.com/sim7600g-h-4g-hat-b.htm), 2026-12-25 | [2026-12-25](https://www.waveshare.com/sim7600g-h-4g-hat-b.htm) | 50 Mbit/s up, in the best case. Falls back to 3G and 2G. Has a GPS receiver |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Job | Take | Why |
|---|---|---|
| A mini PC or a carrier board with a free M.2 slot for Wi-Fi | AX210 | Intel names Linux as supported [1] |
| A computer inside a metal case, or poor reception | AWUS036AXML | two antennas outside, on USB |
| A field robot reports battery and position to your own second radio | RFM95W, or the SX1262 HAT on a Raspberry Pi | no network and no monthly fee. DFRobot's LoRaWAN ESP32-S3 board is the other end: radio, brain, screen and charger in one |
| The same, where a LoRaWAN network exists | Wio-E5 mini | speaks LoRaWAN by text commands [2]; the SX1262 HAT does not [3] |
| State, position and small pictures over 4G | SIM7670G HAT | cheap, up to 5 Mbit/s from the robot [4] |
| Video over 4G | SIM7600G-H HAT (B) | up to 50 Mbit/s from the robot, and 3G and 2G to fall back on [5] |

## How much fits through

| Link | Best case | Good for |
|---|---|---|
| LoRa | 2.4 to 62.5 kbit/s [3] | some numbers every few seconds. No picture, no steering |
| 4G Cat-1 | 5 Mbit/s up [4] | state, maps, one small video |
| 4G Cat-4 | 50 Mbit/s up [5] | video, driving from afar with care |

## ESP-NOW and Wi-Fi to steer a small robot

An [ESP32](../microcontrollers/espressif-esp32-s3.md) needs no module for this. ESP-NOW is Espressif's own radio language between two ESP32: no router, no address, and no phone speaks it.

| Link | Delay | Measured |
|---|---|---|
| ESP-NOW there and back, a few metres, through a USB bridge | half within 3.8 ms, 95 % within 7.5, the worst 24.6; none of 200 lost | by a builder [8] |
| The same beside a camera that sends over Wi-Fi | half within 7 to 12 ms, 95 % within 17 to 35 | the same [8] |
| ESP-NOW one way, 250 bytes, 54 m outdoors | 2.78 ms on average | a paper [9] |
| Wi-Fi outdoors, 30 to 150 m | 20 to 35 ms | on Espressif's site [10] |
| UDP between two ESP32-C5 at 5 GHz | a packet every 1.36 ms, with single gaps up to 19.6 | by a builder [11] |

- **Plan for the longest gap, not for the mean.** The robot must bridge it alone.
- **Three steps when the link falls silent,** after tinyflight: after 0.2 s treat the sticks as centred, after 0.5 to 2 s stop or land, and give control back only after steady packets [16]. Of fourteen small drone programs that we read, five cut the motors in the air, and one flew on with the last stick for 3 s.
- **One owner.** With plain UDP or ESP-NOW anybody who knows the address can steer. Give each robot a password of its own, and let the first phone keep it.
- **ESP-NOW's limits:** 20 partners for each radio, 17 with encryption, all on one channel [15]. Several controllers can share it by time slots: ten of 2 ms, 50 times a second [17].

### A phone on the robot's own Wi-Fi

- **Hand out an address without a gateway and without a DNS server.** An iPhone then stays on the network and keeps its mobile data. With a gateway it takes it for Wi-Fi without internet and may leave [12].
- **Send the DHCP answer to the phone itself,** not as a broadcast, which nobody repeats when it is lost. An ARP request once a second wakes an iPhone that has stopped sending [12].
- **Android sends nothing to a Wi-Fi without internet** unless the app binds itself to that network [13].
- **In a web page, tilt and "keep the screen on" need HTTPS** [14], which a robot's own address can hardly offer. Steer with two thumbs, or write an app.
- **A robot in the router's network** saves power by default and hears commands late. Switch that off with `esp_wifi_set_ps(WIFI_PS_NONE)`. With Bluetooth on, Wi-Fi still pauses [15].

## The band

- **LoRa is free of charge, not free of rules.** Europe uses 863 to 870 MHz, the USA 902 to 928, Australia 915 to 928, India 865 to 867, and
  parts of Asia 923 [6]. The plan for your country is on the same page. The program sets the frequency, and **you** are responsible for it.
- **In Europe the time on air is limited,** in most of the band to 1 % and in some parts to 0.1 % [7]. At 1 % that is 36 seconds in an hour (computed).
- **4G has bands too.** Compare the list on the board's page with those of the operator whose SIM card you use, before you buy.
- **6 GHz Wi-Fi** is not allowed everywhere, and outdoors often not at all.

## Using it

- **Never send with a LoRa or 4G board without its antenna.** It can damage the output stage.
- **LoRa comes in pairs.** Both radios need the same frequency, spreading and bandwidth.
- **4G on Linux:** the SIM7670G appears as a network card over RNDIS or ECM [4]. The operator usually gives such a card no address that can be
  reached from outside, so let the robot call out:
  [Connect a device to the cloud](../../guides/connect-a-device-to-the-cloud.md).
- **ROS 2 over a weak link** loses more than it carries with the usual settings:
  [Choose a ROS 2 middleware](../../guides/choose-a-ros2-middleware.md).

## Traps

- **A fast modem on a weak supply.** While it sends, a modem takes far more current than its average. Feed the board from its own 5 V converter if the
  Pi reports low voltage.
- **The metal shell is a cage.** Bring the antenna outside, away from motors and their cables.
- **4G only means 4G only.** The SIM7670G has no older network to fall back on [4].
- **"Up to 5 km" was measured in the open,** at the slowest rate and with a better antenna [3].

## Alternatives

- [RC receivers](rc-receiver.md): to steer by hand outdoors.
- An [ESP32](../microcontrollers/espressif-esp32.md): the cheapest way to give another board Wi-Fi or Bluetooth.

## Sources

1. [Intel: AX210, specifications](https://www.intel.com/content/www/us/en/products/sku/204836/intel-wifi-6e-ax210-gig/specifications.html), accessed 2026-12-25
2. [Seeed Studio: Wio-E5 mini](https://www.seeedstudio.com/LoRa-E5-mini-STM32WLE5JC-p-4869.html), accessed 2026-12-25
3. [Waveshare: SX1262 LoRa HAT](https://www.waveshare.com/sx1262-868m-lora-hat.htm), accessed 2026-12-25
4. [Waveshare: SIM7670G HAT](https://www.waveshare.com/sim7670g-lte-cat-1-gnss-hat.htm), accessed 2026-12-25
5. [Waveshare: SIM7600G-H 4G HAT (B)](https://www.waveshare.com/sim7600g-h-4g-hat-b.htm), accessed 2026-12-25
6. [The Things Network: frequency plans](https://www.thethingsnetwork.org/docs/lorawan/frequency-plans/), accessed 2026-12-25
7. [The Things Network: duty cycle](https://www.thethingsnetwork.org/docs/lorawan/duty-cycle/), accessed 2026-12-25
8. [yuiseki: ESP-NOW and video measured on a small drone, set-up notes](https://github.com/yuiseki/m5-stampfly-fpv-autonomy/tree/7bd02fc290d93fd557a224eb3cec774bed1e9279/docs), accessed 2026-12-28
9. [Delay of ESP-NOW outdoors, IFIP WONS 2025](https://dl.ifip.org/db/conf/wons/wons2025/1571077625.pdf), accessed 2026-12-28
10. [Espressif: ESP-NOW for outdoor applications](https://developer.espressif.com/blog/esp-now-for-outdoor-applications/), accessed 2026-12-28
11. [ESP-IDF issue 15345: gaps between UDP packets on two ESP32-C5](https://github.com/espressif/esp-idf/issues/15345), accessed 2026-12-28
12. [SparrowFlight: firmware README, part "Link"](https://github.com/lileetung/SparrowFlight/blob/cf2ccd0670f4630827e3ad017ca45280a8501a91/firmware/README.md), accessed 2026-12-28
13. [Android developers: connecting your app to a Wi-Fi device](https://android-developers.googleblog.com/2016/07/connecting-your-app-to-wi-fi-device.html), accessed 2026-12-28
14. [MDN: tilt events of a browser](https://developer.mozilla.org/en-US/docs/Web/API/Window/deviceorientation_event) and [keeping the screen on](https://developer.mozilla.org/en-US/docs/Web/API/Screen_Wake_Lock_API), accessed 2026-12-28
15. [ESP-IDF v5.5.4: Wi-Fi of the ESP32-S3](https://docs.espressif.com/projects/esp-idf/en/v5.5.4/esp32s3/api-guides/wifi.html) and [ESP-NOW](https://docs.espressif.com/projects/esp-idf/en/v5.5.4/esp32s3/api-reference/network/esp_now.html), accessed 2026-12-28
16. [tinyflight: commander, what it does when the sticks fall silent](https://github.com/hybridgroup/tinyflight/tree/34d20854c11f0a6f933d54c3404d0c26d5c4dade/pkg/commander), accessed 2026-12-28
17. [StampFly Ecosystem: time slots for several controllers](https://github.com/M5Fly-kanazawa/stampfly_ecosystem/blob/527d736ca04ba65fb7afea937fea37074400c05b/docs/architecture/tdma-usage.md), accessed 2026-12-28
