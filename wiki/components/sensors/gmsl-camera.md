---
type: part
name: GMSL2 cameras
summary: "Cameras on one thin locking cable of up to 15 m that carries picture, power and trigger: when a robot needs that and when USB is the better choice, which camera runs on which Jetson, Seeed box or Raspberry Pi 5 with which system, and why a camera and a board of different makers seldom work together."
tags: [computer-vision, jetson, raspberry-pi, outdoor]
keywords: [gmsl, gmsl2, gmsl3, gmsl-camera, serdes, serializer, deserializer, fakra, mini-fakra, coax, power-over-coax, poc, sensing, sg3s-isx031c, isx031, isx031c, ar0234, ar0820, imx390, max9295, max9296, max96712, max96717, max96724, technexion, vls-gm2, stereolabs, zed-x-one, zed-r-one, zed-link, waveshare, gmsl-hat, orbbec, gemini-335lg, realsense-d457, e-con-systems, leopard-imaging, surround-view, global-shutter, rolling-shutter, hdr, ip67, ip69k, recomputer, sipl, argus]
kind: camera
alternatives: [usb-camera, raspberry-pi-camera, stereolabs-zed, orbbec-gemini-330, realsense-d400]
evidence: researched
last_verified: 2026-12-29
---

# GMSL2 cameras

GMSL comes from cars. A chip in the camera, the serializer, packs the picture for one thin coaxial cable; a second chip at the computer, the deserializer, unpacks it and hands it on like a camera
on a [flat CSI cable](raspberry-pi-camera.md). The same cable brings the camera its power and the signal to take a picture. **The hard part is not the cable but the driver:** read [what runs where](#what-runs-where) before you buy.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

**Camera**

| Model | Maker | View (°) | Pixels | Rate (Hz) | Eyes apart (mm) | Power (W) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SG3S-ISX031C-GMSL2F-H190XA | Sensing | 196 × 154 | 1920 × 1536 | 30 | — | — | 9-16 | — | 25 × 25 × 18.6 | GMSL2 | [$459](https://www.seeedstudio.com/SG3S-ISX031C-GMSL2F-p-6245.html), 2026-12-29 | [2026-12-29](https://files.seeedstudio.com/products/Sensing/101090101-SG3S-ISX031C-GMSL2F_Datasheet.pdf) | Link of 3 Gbit/s. Picture processor and HDR inside, IP67, under 50 g. A cable is in the box, the board for the computer is not. The maker has lenses from 30 to 196°, Seeed sells this one |
| GMSL-1MP-Camera-A | Waveshare | 196 × 151 | 1280 × 960 | 30 | — | — | 9-12 | — | — | GMSL | [$77.99](https://www.waveshare.com/gmsl-1mp-camera-a.htm), 2026-12-29 | [2026-12-29](https://docs.waveshare.com/GMSL-1MP-Camera-A) | The first GMSL, not GMSL2, with the chip MAX96701. The shop says a plug of code C, the manual code Z. Picture processor inside, IP67. Needs a receiver board |
| GMSL-2MP-Camera-A | Waveshare | 195 × 152 | 1920 × 1080 | 30 | — | — | 9-12 | — | — | GMSL2 | [$119.99](https://www.waveshare.com/gmsl-2mp-camera-a.htm), 2026-12-29 | [2026-12-29](https://docs.waveshare.com/GMSL-2MP-Camera-A) | Rolling shutter, HDR, picture processor inside, IP67. Its sister B sees 118.4 x 62.6°. Needs a receiver board |
| GMSL-3MP-Camera-A | Waveshare | 120 × 92.6 | 1920 × 1536 | 30 | — | — | 9-12 | — | — | GMSL2 | [$199.99](https://www.waveshare.com/gmsl-3mp-camera-a.htm), 2026-12-29 | [2026-12-29](https://www.waveshare.com/gmsl-3mp-camera-a.htm) | HDR of 120 dB, picture processor inside, IP67. Takes up to 0.34 A at 12 V. The maker does not name the shutter. Needs a receiver board |
| GMSL-1MP-Dual-Camera-A | Waveshare | 120 × 76 | 1280 × 800 | up to 60 | 50 | — | 9-12 | 79 | 71 × 25 × 41.8 | GMSL2 | [$219.99](https://www.waveshare.com/product/ai/cameras/binocular-cameras/gmsl-1mp-dual-camera-a.htm), 2026-12-29 | [2026-12-29](https://docs.waveshare.com/GMSL-1MP-Dual-Camera-A) | It gives two pictures and no distances. The maker names 0.05 to 2 m as its working distance. One such camera for each receiver board. No protection class named |
| VLS-GM2-AR0234-C-S83-IR | TechNexion | 73.4 × 50.1 | 1920 × 1200 | up to 120 | — | up to 1.4 | 10.8-26.4 | 45 | 29.5 × 29.5 × 28 | GMSL2 | [$240.50](https://www.technexion.com/shop/serdes/gmsl/gmsl2/vls/vls-gm2-ar0234-c-s83-ir/), 2026-12-29 | [2026-12-29](https://www.technexion.com/shop/serdes/gmsl/gmsl2/vls/vls-gm2-ar0234-c-s83-ir/) | 60 pictures a second at the full size, 120 at 720p. Picture processor inside. No protection class named. Price without a cable |
| ZED X One GS, wide lens | Stereolabs | 110 × 80 | 1920 × 1200 | up to 120 | — | up to 0.94 | — | 55 | 31 × 31 × 52.6 | GMSL2 | [$399](https://www.stereolabs.com/store/products/zed-x-one-gs), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-x-one-gs) | 60 pictures a second at the full size, 120 at 960 x 600. Price without a cable. No protection class named |
| ZED X One S, wide lens | Stereolabs | 110 × 80 | 1920 × 1200 | up to 120 | — | — | — | 37 | 25 × 25 × 38.7 | GMSL2 | [$399](https://www.stereolabs.com/store/products/zed-x-one-s), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-x-one-s) | IP69K with the wide lens; with the narrow and the fisheye lens only if sold from the last quarter of 2026 on. The shop preselects the fisheye lens of 204 x 137°, which costs more. Without a cable |
| ZED X One 4K, wide lens | Stereolabs | 109.9 × 71.8 | 3840 × 2160 | up to 60 | — | up to 1.01 | — | 59 | 31 × 31 × 58.1 | GMSL2 | [$499](https://www.stereolabs.com/store/products/zed-x-one-4k), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-x-one-4k) | Rolling shutter. Only 15 pictures a second at the full size, 60 at 1080p. Without a cable |
| ZED R One HDR, wide lens | Stereolabs | 107 × 83 | 1920 × 1536 | 30 | — | — | — | — | — | GMSL2 | [$499](https://www.stereolabs.com/store/products/zed-r-one-hdr), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-r-one-hdr) | Rolling shutter, HDR of 120 dB, IP69K, -40 to 85 °C. With a mount that tilts. Without a cable. Needs ZED SDK 5.7, not out on 2026-12-29 |
| ZED R One GS, wide lens | Stereolabs | — | 1920 × 1200 | 60 | — | — | — | — | — | GMSL2 | [$449](https://www.stereolabs.com/store/products/zed-r-one-gs), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-r-one-gs) | IP69K, -20 to 60 °C. With a mount that tilts. Without a cable. Needs ZED SDK 5.7, not out on 2026-12-29 |

**Camera link**

| Model | Maker | Supply (V) | Channels | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|
| MAX9296-GMSL-DESER-MODULE | Waveshare | 5 | 2 | — | CSI, FAKRA | [$89.99](https://www.waveshare.com/max9296-gmsl-deser-module.htm), 2026-12-29 | [2026-12-29](https://docs.waveshare.com/MAX9296-GMSL-Deser-Module) | Chip MAX9296A, takes GMSL and GMSL2, feeds the cameras with 12 V. On the Jetson kit only the socket CAM1, with JetPack 6.2.2 (R36.5.0) or 7.2 (R39.2). For Waveshare's own cameras |
| MAX9296-GMSL-HAT | Waveshare | 5 | 2 | — | CSI, FAKRA | [$89.99](https://www.waveshare.com/max9296-gmsl-hat.htm), 2026-12-29 | [2026-12-29](https://docs.waveshare.com/MAX9296-GMSL-HAT) | Chip MAX9296A. Its driver is made for named versions of Raspberry Pi OS only. For Waveshare's own cameras |
| reComputer Robotics GMSL Board (100071398) | Seeed Studio | — | 4 | 86 × 31 × 18 | mini FAKRA | [$49](https://www.seeedstudio.com/reComputer-Robotics-GMSL-board-p-6511.html), 2026-12-29 | [2026-12-29](https://www.seeedstudio.com/reComputer-Robotics-GMSL-board-p-6511.html) | Chip MAX96712. One Mini-FAKRA plug for all four cameras, the cable that splits it is extra. Needs Seeed's own JetPack |
| ZED Link Mono | Stereolabs | 9-14 | 1 | — | FAKRA | [$139](https://www.stereolabs.com/store/products/zed-link-capture-card-mono), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-link-capture-card-mono) | For ZED cameras only, one at a time, and not on an AGX Orin. A supply is extra |
| ZED Link Duo | Stereolabs | 9-19 | 4 | — | FAKRA | [$379](https://www.stereolabs.com/store/products/zed-link-capture-card), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-link-capture-card) | For ZED cameras only. Only two if they are ZED X One 4K, ZED R HDR or R Max HDR. Needs its own supply unless it sits on an AGX Orin kit |
| ZED Link Quad | Stereolabs | 9-19 | 8 | — | FAKRA | [$489](https://www.stereolabs.com/store/products/zed-link-capture-card-quad), 2026-12-29 | [2026-12-29](https://www.stereolabs.com/store/products/zed-link-capture-card-quad) | For ZED cameras only. Only four if they are ZED X One 4K, ZED R HDR or R Max HDR. Needs its own supply |

**To draw a case or a mount**

Measure your own part before you print.

| Model | CAD file |
|---|---|
| ZED X One GS, wide lens | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/c5be242e1255af90e27beaa7174acf9cc7aca99a.step/ZED%20X%20One%20GS%20-%20Wide%20lens.step) |
| ZED X One S, wide lens | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/6d9a2211098c91c98b66a282849b57431c565447.step/ZED%20X%20One%20S%20-%20Wide%20lens.step), with its field of view drawn as a solid |
| ZED X One 4K, wide lens | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/64b959490d8422143ccf36d022b749d7bdba957e.step/ZED%20X%20One%204K.step) |
| ZED R One HDR, wide lens | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/82ac0249c77164ef0e09e660dbbec0df1261b4bd.step/ZED%20R%20One%20HDR%20-%20Wide%20lens.step) |
| ZED R One GS, wide lens | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/e5931731a395d925f4fd13912a8c84c30499cd46.step/ZED%20R%20One%20GS%20-%20Wide%20lens.step) |
| ZED Link Mono | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/49a8a383d9f87e77dee718414862bd7b995989c9.step/ZED%20Link%20Mono.step) |
| ZED Link Duo | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/b1c8fac12ba6db6b5549e66a3ee52899d2cefefb.step/ZED%20Link%20Duo.step) |
| ZED Link Quad | [STEP](https://cdn.sanity.io/files/s18ewfw4/staging/9d226141304ca637bfe41d15ce77b70bf88dd3c9.step/ZED%20Link%20Quad.step) |
<!-- models:end -->

Cameras of this kind that measure distance stand on their own pages: [Orbbec Gemini 335Lg, 305g and 345Lg](orbbec-gemini-330.md), [RealSense D457](realsense-d400.md), [Stereolabs ZED X and ZED R](stereolabs-zed.md).

## Do you need it?

| What | GMSL2 | USB 3 | Network cable (GigE) | Flat cable (CSI) |
|---|---|---|---|---|
| Length | 15 m on coax [1] | 3 m reliably [1] | 100 m [1] | on a circuit board's scale: centimetres [2] |
| Speed, one way | 3 or 6 Gbit/s [3] | up to 5 Gbit/s, shared by the cameras on one controller [1][4] | 1 Gbit/s [1] | depends on the board |
| Power and trigger on the same cable | yes [1] | power; the trigger needs a wire of its own [1] | power with PoE; the trigger needs a wire of its own [1] | power |
| Plug | FAKRA, snaps in [5] | works loose unless it has screws | clicks in | a clamp that opens easily |
| Computer | a Jetson with the right board and driver; some for a Raspberry Pi 5 | any | any | Raspberry Pi, Jetson |

The lines for plug and computer are partly our own judgement.

- **Take it** when a camera sits metres away from the computer, on a part that moves or shakes, when four to eight cameras must take their pictures at the same moment, or when water and dust get at the plugs.
- **Do not take it** for one or two cameras within 2 m of the computer. A [USB camera](usb-camera.md) costs a fraction and runs at once.
- **A far camera and no Jetson?** Take one with a [network cable and PoE](smart-camera.md).

**It is not the cure for delay.** The link itself adds some tens of microseconds, says the maker of the chips [1]. The camera and the software add far more:

| From the scene to your program | Delay | Who says it |
|---|---|---|
| Stereolabs, GMSL2, 1920 x 1200 at 60 pictures a second | 33 to 50 ms | the maker expects it, not measured [4] |
| the same at 960 x 600 and 120 pictures a second | 17 to 25 ms | the maker [4] |
| Stereolabs, USB, 720p at 60 pictures a second | 50 to 67 ms | the maker [4] |
| One user's test with a clock on a screen: ZED X at 1200 lines and 60 pictures a second, AGX Orin | 110 to 130 ms | one user, 2025, with older software; the screen counts too [6] |
| The same user's ZED 2i on USB, 720p at 60 | 60 ms | the same [6] |

Stereolabs' support puts the gain over USB at about 10 ms, and calls it steadier rather than faster [6]. **More pictures a second shorten the delay more than another cable does.**

## Global or rolling shutter

A global shutter takes the whole picture at one moment. A rolling one reads it line by line, so a robot that turns sees straight posts lean: at 57° a second a post shifts by up to 33 pixels between the top and the bottom line (computed for 110° on 1920 pixels
and a reading time of 33 ms, the longest possible at 30 pictures a second). **For markers, mapping, stereo and grasping in motion take a global shutter.** For looking round, for people and for hard light a rolling one with HDR is better: it shows the shade and the sky in one picture.

| Global | Rolling |
|---|---|
| TechNexion AR0234, ZED X One GS and S, ZED R One GS, Waveshare's double camera; with depth: Gemini 335Lg and 305g, D457, ZED X, ZED R GS | ZED X One 4K, ZED R One HDR, Waveshare's 2MP |

Sensing and Waveshare do not name the shutter of their 3-megapixel cameras. Sensing's has Sony's ISX031 [24], which Stereolabs calls a rolling one with HDR in its own camera [5].

## What runs where

State of 2026-12-29. **Buy camera, board and system as one set from one line of this table.**

| Computer | Board for the cameras | Cameras | System |
|---|---|---|---|
| **Raspberry Pi 5** | Waveshare MAX9296 HAT or module: two cameras | Waveshare's own | Raspberry Pi OS of 2025-05-13, 2026-06-18 or 2026-10-06, and no other [7] |
| **Jetson Orin Nano or NX developer kit** | Waveshare MAX9296 module: two cameras, only on the socket CAM1 | Waveshare's own | JetPack 6.2.2 or 7.2 [8] |
| the same | TechNexion VL-GM2-8CAM-RPI22 | TechNexion VLS-GM2 | JetPack 6.1, 6.2, 6.2.1, 6.2.2 [9]; 7.2, 7.2.1 [10]. TechNexion names only the Orin Nano |
| the same | Sensing SG4A-NONX-G2Y-A1: four cameras, 12 V | Sensing | JetPack 6.0, 6.1, 6.2; 7.2 only through SIPL [11] |
| the same | Stereolabs ZED Link Mono, Duo; Quad only on the AGX Orin | Stereolabs only. ZED R and ZED R One need ZED SDK 5.7, which was not out on 2026-12-29 | JetPack 6.1 to 6.2.3, 7.2.1, 7.2.2; **not 7.2.0** [12] |
| **reComputer Robotics J30, J40** | Seeed's GMSL Board: four cameras | Sensing SG3S-ISX031C, SG2-AR0233C, SG2-IMX390C, SG8S-AR0820C; Gemini 335Lg | Seeed's own JetPack 6.2 or 7.2, the build with "gmsl" in its name [13] |
| the same | the same | ZED X family | Seeed's JetPack 7.2, or its driver package on 6.2 or 7.2 [14] |
| the same | the same | TechNexion VLS-GM2 | JetPack 6.2, with TechNexion's driver package or its own image [15] |
| **reComputer Mini J50, Robotics J50** | Seeed's extension: eight cameras | the four of Sensing [16]; Gemini 335Lg [17]; ZED X family [14] | Seeed's JetPack 6.2.1 or 7.2 [14][16] |
| **reServer Industrial J501** | its GMSL board: eight cameras | Sensing SG3S-ISX031C | JetPack 6.2, none of 7 [18] |
| **reComputer J6014, J6015** (Thor) | Seeed's extension: eight cameras | the four of Sensing and Gemini 335Lg [31]; ZED X family [14] | Seeed's JetPack 7.2 |
| **Jetson AGX Orin developer kit** | Sensing SG8A-AGON-G2Y-A1: eight cameras | Sensing | JetPack 5.1.2, 6.2, 6.2.1, 7.2, 7.2.1, 7.2.2; not 6.0 or 6.1 [19] |
| the same | FG96-8CH-V2: eight cameras | Gemini 335Lg, 345Lg, 305g | JetPack 6.0, 6.2, 7.2 [17] |
| the same | RealSense's own board, with an adapter board of Leopard Imaging | RealSense D457 | JetPack 6.0 to 6.2.1. For 7.2 the driver describes another board, the FG12-16CH [20] |
| **Jetson AGX Thor developer kit** | Sensing TRD1 G2A: eight cameras | Sensing | JetPack 7.0, 7.1, 7.2, 7.2.2; 7.2.1 is not on the list [21] |

- **Other Orbbec cameras on a Seeed box:** Orbbec lists the 338Lg, 345Lg and 305g as checked on the Robotics J30 to J50 and the Mini J501 too, with a driver from Seeed [17]. Seeed's own pages name only the 335Lg: ask before you buy.
- **A box of the camera's maker saves all of this:** the [ZED Box](https://www.stereolabs.com/store) has plugs for ZED cameras and brings the driver.
- **SIPL** is another way into the camera on JetPack 7.2. Sensing's package for the Orin Nano brings NVIDIA's program `nvsipl_camera` for it [11]. A program that opens `/dev/video0` may not find the camera: ask before you buy.
- **On a Raspberry Pi 5 and in a first test on a Jetson kit** Waveshare's module is by far the cheapest way in. **For a robot in series** we would take a Seeed box with Sensing or Orbbec, because the shop sells both and documents the pair.

## Using it

**On a Seeed box** [13]:

1. Flash the JetPack with "gmsl" in its name. The plain one from NVIDIA does not know the board.
2. With the power off, push the cable in until it clicks.
3. Choose the camera and restart:

   ```bash
   sudo /opt/nvidia/jetson-io/jetson-io.py
   ```

   `Seeed GMSL 1X4 3G` is for the SG3S whose name goes on with `GMSL2F`, `Seeed GMSL 1X4 6G` for its sister `GMSL2-H` [22], the SG2 and the SG8S, `Orbbec Gemini 335Lg` for that one. You choose one for the whole board, so plan the same kind of camera for all four plugs (our conclusion).
4. Look for `/dev/video0`, set the size, and turn on the common trigger when several cameras must see the same moment [22]:

   ```bash
   v4l2-ctl -d /dev/video0 --set-fmt-video=width=1920,height=1536 -c sensor_mode=0
   v4l2-ctl -d /dev/video0 --set-ctrl=trig_mode=1
   ```

**In ROS 2:** Orbbec's and Stereolabs' own packages know their cameras on GMSL2 ([Orbbec](orbbec-gemini-330.md), [Stereolabs](stereolabs-zed.md)). For Sensing, Waveshare and TechNexion we found no package of the maker; where the camera appears as `/dev/video0`, a common
camera node for V4L2 can read it, if it takes the format YUYV or UYVY.

**Look for a picture processor (ISP) inside.** The cameras of Sensing, Waveshare and TechNexion in the list have one and send finished colours (YUV). A "RAW" camera leaves that work to the Jetson, with settings made for its sensor and lens.

## Traps

- **Same link, still no picture.** Camera and board must speak the same speed, 3 or 6 Gbit/s, and the driver must know this sensor behind this chip on this board. Seeed warns that even a different ending of the name changes the lens and the chip [23].
- **An update can switch the cameras off.** `apt upgrade` may bring another kernel, and the driver no longer fits, Stereolabs warns [12]. Hold the packages whose name begins with `nvidia-l4t`, and keep a copy of the working disk.
- **7.2.0 or 7.2.1?** Stereolabs' own driver needs 7.2.1 or 7.2.2 [12]. Seeed's packages for the ZED X on its boxes are made for 7.2.0 [14]. Do not mix the two.
- **Never plug in or out under power** [14]. The cable carries the camera's supply.
- **The supply on the cable differs.** Sensing's camera takes 9 to 16 V [24], Waveshare's 9 to 12 V, TechNexion's 10.8 to 26.4 V [25], Stereolabs' 6 to 30 V [32]. Waveshare's board for four cameras gives 9 V [26], too little for TechNexion's; its board for two gives 12 V, and so do Stereolabs' cards [32]. Measure what your board gives before you join two makers.
- **FAKRA has codes.** Most of these cameras have code Z. The Gemini 345Lg has code C [28]. For Waveshare's 1MP the shop says C [27], its manual says Z, and Waveshare's own boards have code Z: ask before you buy. Boards for four cameras often have one **Mini-FAKRA** plug: you need the cable that splits it into four, and it costs extra.
- **15 m is for good coax.** The maker of the chips writes "15+ meters with coax" [1]. Sensing's list goes on to 20 m for its own camera of 3 Gbit/s [24]. Thin, much bent or often joined cable carries less: test with the cable that will be in the robot.
- **A coaxial cable is not made for endless bending.** In an arm lead it in a wide loop, and keep a spare one.
- **"GMSL" without the 2** is the older kind. Waveshare's 1MP camera has it. A GMSL2 board can read it only if its maker says so.
- **IP67 is the camera, not the plug.** Ask for a cable that is tight too. Sensing sells such ones [24], and Orbbec promises its IP65 only with them [29].

## Not in the list, and why

- **e-con Systems** has the widest choice, some with IP69K. Its global-shutter STURDeCAM25 for the AGX Orin costs more than twice TechNexion's, as a kit for one camera, and its page names JetPack 6.2 [30]. Worth a look for a product in series.
- **Leopard Imaging and D3 Embedded:** made for cars and for series. We have not compared their models and prices.
- **Waveshare's ISX031 cameras:** more than twice the price of its 3MP one, with the same pixels and HDR. Take them only for the view of 197° or if you want a sensor whose name you know.
- **Arducam:** announces kits with 8 and 12 megapixels. Its page gives no list of systems that they run on.

## Alternatives

- [USB cameras](usb-camera.md): the usual choice for arms and small robots.
- [Raspberry Pi cameras](raspberry-pi-camera.md): lighter and cheaper, a hand's breadth from the board.
- [Smart cameras](smart-camera.md) with a network cable: far away, on any computer.
- The boxes and boards that take GMSL2: [Seeed reComputer](../computers/seeed-recomputer.md), [Jetson carrier boards](../computers/jetson-carrier-board.md).

## Sources

1. [Analog Devices: Building High Performance Robotic Vision with GMSL, with a table against USB and Ethernet](https://www.analog.com/en/resources/technical-articles/building-high-performance-robotic-vision-with-gmsl.html), accessed 2026-12-29
2. [Seeed wiki: GMSL2, and how it differs from CSI](https://wiki.seeedstudio.com/jetson_mobile_robot_gmsl_automotive_grade_multi_camera/), accessed 2026-12-29
3. [Analog Devices: MAX96717, a serializer](https://www.analog.com/en/products/max96717.html), accessed 2026-12-29
4. [Stereolabs docs: frame rate and latency](https://docs.stereolabs.com/docs/development/zed-sdk/modules/camera/frame-rate-and-latency), accessed 2026-12-29
5. [Stereolabs: ZED R, with FAKRA and the ISX031 explained](https://www.stereolabs.com/products/zed-r), accessed 2026-12-29
6. [Stereolabs forum: latency of the ZED X Mini](https://community.stereolabs.com/t/latency-zed-x-mini-gsml2/9999), accessed 2026-12-29
7. [Waveshare docs: MAX9296 module on a Raspberry Pi](https://docs.waveshare.com/MAX9296-GMSL-Deser-Module/RaspberryPi), accessed 2026-12-29
8. [Waveshare docs: MAX9296 module on a Jetson Orin](https://docs.waveshare.com/MAX9296-GMSL-Deser-Module/Jetson-Orin), accessed 2026-12-29
9. [TechNexion docs: Orin Nano kit with JetPack 6](https://developer.technexion.com/docs/embedded-vision/gmsl/nvidia/jetson-developer-kits/jetson-orin-nano/jetpack-6.x), accessed 2026-12-29
10. [TechNexion docs: Orin Nano kit with JetPack 7.2](https://developer.technexion.com/docs/embedded-vision/gmsl/nvidia/jetson-developer-kits/jetson-orin-nano/jetpack-7.2), accessed 2026-12-29
11. [Sensing: drivers for the Orin Nano and NX, SG4A-NONX-G2Y-A1](https://github.com/SENSING-Technology/nvidia-jetson-camera-drivers/tree/main/Jetson%20Orin%20Nano%26NX%20Devkit/SG4A-NONX-G2Y-A1), accessed 2026-12-29
12. [Stereolabs docs: supported platforms](https://docs.stereolabs.com/docs/development/zed-sdk/supported-platforms), accessed 2026-12-29
13. [Seeed wiki: Robotics J401, images and GMSL](https://wiki.seeedstudio.com/recomputer_jetson_robotics_j401_getting_started/), accessed 2026-12-29
14. [Seeed wiki: ZED X cameras on the reComputer Robotics](https://wiki.seeedstudio.com/zed_x_gmsl_cameras_on_recomputer_robotics/), accessed 2026-12-29
15. [TechNexion docs: Seeed reComputer Robotics J401](https://developer.technexion.com/docs/embedded-vision/gmsl/nvidia/partner-platforms/seeed-recomputer-robotics-j401), accessed 2026-12-29
16. [Seeed wiki: Mini J501, images and GMSL](https://wiki.seeedstudio.com/recomputer_j501_mini_getting_started/), accessed 2026-12-29
17. [Orbbec docs: computers and systems for its GMSL cameras](https://doc.orbbec.com/documentation/GMSL%20Camera%20Platform%20Compatibility%20&%20Multi-Camera%20Sync/Orbbec%20GMSL%20Cameras%20Supported%20Hosts%20and%20System%20Requirements), accessed 2026-12-29
18. [Seeed wiki: eight GMSL cameras on the reServer Industrial J501](https://wiki.seeedstudio.com/multiple_cameras_with_jetson/), accessed 2026-12-29
19. [Sensing: drivers for the AGX Orin, SG8A-AGON-G2Y-A1](https://github.com/SENSING-Technology/nvidia-jetson-camera-drivers/tree/main/Jetson%20AGX%20Orin%20Devkit/SG8A-AGON-G2Y-A1), accessed 2026-12-29
20. [RealSense: GMSL driver for the D457](https://github.com/realsenseai/realsense_mipi_platform_driver), accessed 2026-12-29
21. [Sensing: drivers for the AGX Thor, TRD1 G2A](https://github.com/SENSING-Technology/nvidia-jetson-camera-drivers/tree/main/Jetson%20AGX%20Thor%20Devkit/TRD1_G2A), accessed 2026-12-29
22. [Seeed wiki: Sensing GMSL2 cameras](https://wiki.seeedstudio.com/sensing_gmsl_cameras/), accessed 2026-12-29
23. [Seeed wiki: camera guide for Jetson](https://wiki.seeedstudio.com/jetson/camera-selection-guide/), accessed 2026-12-29
24. [Sensing: data sheet of the SG3S-ISX031C-GMSL2F](https://files.seeedstudio.com/products/Sensing/101090101-SG3S-ISX031C-GMSL2F_Datasheet.pdf), accessed 2026-12-29
25. [TechNexion: VLS-GM2-AR0234-C-S83-IR](https://www.technexion.com/shop/serdes/gmsl/gmsl2/vls/vls-gm2-ar0234-c-s83-ir/), accessed 2026-12-29
26. [Waveshare docs: GMSL-Module-Board-4CH-A](https://docs.waveshare.com/GMSL-Module-Board-4CH-A), accessed 2026-12-29
27. [Waveshare: GMSL-1MP-Camera-A](https://www.waveshare.com/gmsl-1mp-camera-a.htm), accessed 2026-12-29
28. [Orbbec store: Gemini 345Lg](https://store.orbbec.com/products/gemini-345lg), accessed 2026-12-29
29. [Seeed wiki: Orbbec Gemini 335Lg](https://wiki.seeedstudio.com/orbbec_gemini_335lg/), accessed 2026-12-29
30. [e-con Systems: STURDeCAM25 for the AGX Orin](https://e-consystems.com/nvidia-cameras/jetson-agx-orin-cameras/fhd-ar0234-IP67-global-shutter-gmsl2-multi-camera.asp), accessed 2026-12-29
31. [Seeed wiki: J601, hardware and GMSL](https://wiki.seeedstudio.com/jetson/recomputer_robotics_j601/hardware_and_interface_usage/), accessed 2026-12-29
32. [Stereolabs docs: power of its GMSL2 cards and cameras](https://docs.stereolabs.com/docs/products/embedded/zed-link-capture-card/gmsl2/gmsl-2-power-requirements), accessed 2026-12-29
