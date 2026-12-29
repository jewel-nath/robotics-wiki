---
type: part
name: Air and climate sensors
summary: "Temperature, humidity, pressure, CO2, vapours and dust: which small sensor answers which question, where to put it on a warm robot, and why none of them is a gas alarm."
tags: [iot, safety, raspberry-pi, arduino]
keywords: [climate-sensor, temperature, humidity, pressure, gas, co2, voc, air-quality, dust, smoke, bme280, bme688, sht40, scd41, pmsa003i, ds18b20, dht22, barometer, battery-temperature, stcc4, sen0678, dfrobot]
kind: climate-sensor
alternatives: [battery, bms]
evidence: researched
last_verified: 2026-12-24
---

# Air and climate sensors

Two jobs on a robot: watch its own parts, and measure the room it drives through.

**None of these is a gas or fire alarm.** They are not certified for that. Do not trust a person's life to one: buy a tested alarm.

<!-- models:start -->
The figures are the maker's own, read on the day in the column "Read", unless that column names somebody else. Prices are in USD, without shipping and tax, each with its day.

| Model | Maker | Rate (Hz) | Logic (V) | Supply (V) | Mass (g) | Size (mm) | Bus or plug | Price | Read | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| BME280 board (2652) | Adafruit | — | — | 3-5 | — | 25.2 × 18 × 4.6 | I2C, SPI | [$14.95](https://www.adafruit.com/product/2652), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/2652) | Within 1 °C, 3 % humidity and 1 hPa |
| SHT40 board (4885) | Adafruit | — | — | 3.3-5 | — | — | I2C | [$5.95](https://www.adafruit.com/product/4885), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/4885) | Within 0.2 °C and 1.8 % humidity, typically. Always address 0x44 |
| DS18B20 with cable (381) | Adafruit | — | — | 3-5.5 | — | — | 1 wire | [$9.95](https://www.adafruit.com/product/381), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/381) | Within 0.5 °C from -10 to 85 °C. Many on one pin. The cable stands 100 °C at most. A reading takes up to 0.75 s |
| BME688 board (5046) | Adafruit | — | — | 3.3-5 | — | 25.5 × 17.6 × 4.6 | I2C, SPI | [$19.95](https://www.adafruit.com/product/5046), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/5046) | One number for all vapours together; it cannot tell gases apart. Run it for 48 hours first |
| SCD-41 board (5190) | Adafruit | — | — | 3.3-5 | — | 25.5 × 22.8 × 7.7 | I2C | [$49.95](https://www.adafruit.com/product/5190), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/5190) | 400 to 5,000 ppm, within 40 ppm and 5 %. Always address 0x62 |
| PMSA003I board (4632) | Adafruit | 1 | 3.3 | 3.3-5 | 28 | 51 × 35.5 × 13.6 | I2C | [$44.95](https://www.adafruit.com/product/4632), 2026-12-24 | [2026-12-24](https://www.adafruit.com/product/4632) | Always address 0x12. Takes up to 0.1 A |
| STCC4 CO2 sensor (SEN0678) | DFRobot | — | — | 3.3-5 | — | — | Gravity, I2C | [$14.90](https://www.dfrobot.com/product-3098.html), 2026-12-29 | [2026-12-29](https://wiki.dfrobot.com/sen0678) | Within 100 ppm and 10 %, where the SCD-41 has 40 ppm and 5 %. 400 to 5,000 ppm, 10 to 40 °C. Feels the heat conduction of the air, not the gas alone. Right only after up to 12 hours, and it wants fresh air once a week. Address 0x64 or 0x65. About 1 mA |

**To draw a case or a mount**

A place such as (4.8, 2) is the middle of a hole, in millimetres from the left and from the lower edge of the board, seen from the side with the higher parts. Nobody held these numbers against a real part: measure yours before you print.

| Model | CAD file | Board (mm) | Holes (mm) | Parts (mm) | What stands out (mm), and notes |
|---|---|---|---|---|---|
| BME280 board (2652) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/2652%20Adafruit%20BME280/2652%20BMP280%20STEMMA%20QT.step) | 25.4 × 17.78 × 1.57 | 4 × Ø2.5 to 2.54, 20.32 × 12.7 apart, the first at (2.54, 2.54) | 2.96 above, 0 below | — |
| SHT40 board (4885) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/0be074c1c4855bdb660f1d18809d5897756d6f3c/4885%20SHT40%20Sensor/4485%20SHT40.step) | 25.4 × 17.78 × 1.57 | 4 × Ø2.5, 20.32 × 12.7 apart, the first at (2.54, 2.54) | 2.96 above, 0 below | — |
| BME688 board (5046) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/5046%20BME688%20Sensor/5046%20BME688%20Sensor.step), licence MIT | 25.4 × 17.78 × 1.57 | 4 × Ø2.5 to 2.54, 20.32 × 12.7 apart, the first at (2.54, 2.54) | 2.96 above, 0 below | — |
| PMSA003I board (4632) | [STEP](https://github.com/adafruit/Adafruit_CAD_Parts/blob/main/4632%20PMSA003I/4632%20PMSA003I.step), licence MIT | — | — | — | — |
<!-- models:end -->

Lines without a source number are the wiki's own advice, or follow from the figures above.

## Which one

| Question | Take | Why |
|---|---|---|
| Is the battery or a motor too hot? | DS18B20 on its cable | steel tip, many on one pin |
| The weather in the room | SHT40 | the most exact here, and cheap |
| The same with air pressure | BME280 | pressure also tells height: about 1 m [1] |
| Is it time to open a window? | SCD-41 | measures CO2 itself, where cheaper ones guess it from vapours [2] |
| The same for less money, roughly | STCC4 board, SEN0678 | within 100 ppm and 10 % [7]. It feels how the air carries heat, so do not let warm motors blow on it |
| Does something smell? | BME688 | says "more" or "less" |
| Dust, smoke of a fire far off | PMSA003I | counts particles by size, once a second [3] |

## Using it

- **Away from the warm parts.** Computer, motors and the sensor's own board heat the air round it. Put it at the front or on a mast, in moving air, with a
  slot between it and the rest.
- **Let the robot stand a moment** before it writes a value on a map.
- **For a battery** tape the DS18B20 to the middle cell, under a layer of foam. The limits for charging are on the page of
  [batteries](../power/battery.md). A [BMS](../power/bms.md) with its own temperature sensor comes first: it can cut the power by itself.
- **The DS18B20 needs a resistor** of 4.7 kΩ from data to its supply. It is in Adafruit's bag [4].
- **Give the BME688 48 hours** to settle when new, and 30 minutes after each start [5].

## Traps

- **"Gas sensor" is one number for all.** Adafruit says of the BME688 that it cannot tell gases or alcohols apart [5]. An app that shows "CO" from it guesses.
- **The DHT22 of old tutorials** gives a value only every 2 seconds, needs a pin for each sensor, and Adafruit no longer stocks it [6]. Take an SHT40.
- **Height from pressure drifts with the weather.** Good for one flight or one lift ride, not for a day. [What it is worth on a drone](barometer.md).
- **The SCD-41 wants a quiet supply** [2]. Do not hang it on the servos' 5 V.
- **The cable of the DS18B20** stands 100 °C, its chip 125 °C [4]. For a motor's winding take another sensor.

## Alternatives

- **The temperature that servos, drivers and the computer report** themselves. Read that before you add a sensor.
- **Ready room sensors** on Wi-Fi or Zigbee, when the place matters and not the robot.

## Sources

1. [Adafruit: BME280 board](https://www.adafruit.com/product/2652), accessed 2026-12-24
2. [Adafruit: SCD-41 board](https://www.adafruit.com/product/5190), accessed 2026-12-24
3. [Adafruit: PMSA003I board](https://www.adafruit.com/product/4632), accessed 2026-12-24
4. [Adafruit: DS18B20 with cable](https://www.adafruit.com/product/381), accessed 2026-12-24
5. [Adafruit: BME688 board](https://www.adafruit.com/product/5046), accessed 2026-12-24
6. [Adafruit: DHT22](https://www.adafruit.com/product/385), accessed 2026-12-24
7. [DFRobot: STCC4 CO2 sensor](https://www.dfrobot.com/product-3098.html), accessed 2026-12-29
