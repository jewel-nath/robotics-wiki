"""The ESP32-S3 pin-map checker: PCB freeze gate, step 1.

    python check-esp32s3-pin-map.py pin-map.json   check a pin map
    python check-esp32s3-pin-map.py --self-test    the negative cases

Run it on a pin-map JSON before any schematic work (step 1 of the pcb-freeze-gate
skill). The map lists every signal and its GPIO; the checker says which pins
do not exist, which are taken by the module's own flash/PSRAM/USB, which carry
boot-time obligations, and which are claimed twice.

Every rule below carries its evidence label:

  documented  ESP32-S3 Series Datasheet v2.2 (Espressif): section 2 Pins
              (tables 2-3 and 2-4, restrictions 2.3.4, flash mapping 2.6) and
              section 3 Boot Configurations. File:
              https://documentation.espressif.com/esp32-s3_datasheet_en.pdf
  documented  ESP-IDF GPIO reference, esp32s3:
              https://docs.espressif.com/projects/esp-idf/en/latest/esp32s3/api-reference/peripherals/gpio.html
  documented  ESP32-S3-WROOM-1 & WROOM-1U Datasheet v1.8 (Espressif), table 3-1 Pin
              Definitions: which GPIOs reach a module pad. File:
              https://documentation.espressif.com/esp32-s3-wroom-1_wroom-1u_datasheet_en.pdf
  documented  ESP32-S3 Hardware Design Guidelines v1.9 (Espressif, 2026-11-27), schematic
              checklist, section ADC: the voltage an analog pin may have at start. Not in the
              datasheets:
              https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s3/schematic-checklist.html

Nothing was checked on a real board yet: the whole file is `documented`, never
`verified`.

Map format (a filled example is beside this script, pin-map.example.json):

    {
      "board": "my-robot-v1",
      "module": {"part": "esp32-s3-wroom-1", "psram": "quad",       # none | quad | octal
                 "vdd_spi_1v8": false, "embedded_flash": true},    # part: a key of MODULE_PADS
      "native_usb": true,        # GPIO19/20 carry USB D-/D+
      "uart0_console": true,     # GPIO43/44 stay UART0
      "external_32k_xtal": false,
      "wifi": true,              # default true: ADC2 does not work while Wi-Fi runs
      "signals": [
        {"name": "lidar-uart-rx", "gpio": 18, "dir": "in",       # in | out | io
         "interrupt": true, "wake": false,
         "function": "U1RXD via the GPIO matrix", "notes": "why a costly pin is used"},
        {"name": "battery-sense", "gpio": 1, "dir": "in",
         "analog": true, "volts_at_start": [1.0, 1.4]}           # lowest and highest at power-up
      ]
    }

Exit codes: 0 no errors (warnings allowed, each must be written down before the
schematic), 1 violations found, 2 the map could not be read.
Standard library only.
"""
import argparse
import json
import sys

# --- the rules' data, each line with its source (see the docstring) ---------
VALID_GPIOS = frozenset(range(0, 22)) | frozenset(range(26, 49))     # 22-25 do not exist [datasheet §2]
FLASH_PINS = {26: "SPICS1", 27: "SPIHD", 28: "SPIWP", 29: "SPICS0",
              30: "SPICLK", 31: "SPIQ", 32: "SPID"}                  # embedded flash [datasheet §2.6]
OCTAL_PSRAM_PINS = {33: "SPIIO4", 34: "SPIIO5", 35: "SPIIO6",
                    36: "SPIIO7", 37: "SPIDQS"}                      # octal PSRAM only [datasheet §2.3.4]
VDD_SPI_1V8_PINS = {47: "SPICLK_N", 48: "SPICLK_P"}                  # 1.8 V on R8V/R16V [datasheet §2.6 note]
STRAPPING = {0: "boot mode, with GPIO46 (weak pull-up)",
             3: "JTAG signal source (floating)",
             45: "VDD_SPI voltage (weak pull-down)",
             46: "boot mode and ROM message printing (weak pull-down)"}  # [datasheet §3]
USB_PINS = {19: "USB_D-", 20: "USB_D+"}                              # [datasheet §2]
JTAG_PINS = {39: "MTCK", 40: "MTDO", 41: "MTDI", 42: "MTMS"}         # default JTAG [datasheet §2]
UART0_PINS = {43: "U0TXD", 44: "U0RXD"}                              # default UART0 [datasheet §2]
XTAL32_PINS = {15: "XTAL_32K_P", 16: "XTAL_32K_N"}                   # external 32 kHz crystal [datasheet §2]
RTC_GPIOS = frozenset(range(0, 22))                                  # deep-sleep wake [datasheet table 2-6]
# Power-up glitches, before any firmware runs [datasheet table 2-2]. A high one can fire an enable or
# wake a sleep line; a low one only pulls a line low for about 60 us.
GLITCH_HIGH = {18: "low, then high, about 60 us each",
               19: "two high pulses of about 60 us", 20: "two high pulses of about 60 us"}
GLITCH_LOW = frozenset(range(1, 18))                                 # GPIO1-17: low for about 60 us
ADC1_PINS = frozenset(range(1, 11))                                  # GPIO1-10 [datasheet §2.3.3]
ADC2_PINS = frozenset(range(11, 21))                                 # GPIO11-20 [datasheet §2.3.3]
ADC_START_BAND = (1.4, 2.0)                                          # volts to stay out of for 5 ms after EN rises [guidelines v1.9, ADC]
TOUCH_PINS = frozenset(range(1, 15))                                 # GPIO1-14 [datasheet §2.3.3]
# GPIOs that reach a pad of the module; a chip GPIO without a pad cannot be wired at all.
# WROOM-1 and -1U share one pin table: GPIO0-21 and 35-48; 26-34 stay inside [module datasheet v1.8, table 3-1]
WROOM1_PADS = frozenset(range(0, 22)) | frozenset(range(35, 49))
MODULE_PADS = {"esp32-s3-wroom-1": WROOM1_PADS, "esp32-s3-wroom-1u": WROOM1_PADS}
DIRECTIONS = ("in", "out", "io")


def check_map(cfg):
    """Returns (errors, warnings, infos); each is a list of strings."""
    errors, warnings, infos = [], [], []
    module = cfg.get("module", {})
    psram = module.get("psram", "none")
    native_usb = cfg.get("native_usb", False)
    uart0_console = cfg.get("uart0_console", False)
    xtal32 = cfg.get("external_32k_xtal", False)

    signals = cfg.get("signals")
    if not isinstance(signals, list):
        return (["the map has no 'signals' list"], [], [])

    part = module.get("part", "")
    pads = MODULE_PADS.get(part)
    if pads is None:
        warnings.append("module '%s' has no pad table here (known: %s): pins are checked against the chip only, "
                        "so a GPIO with no module pad would pass; add the module's pin table first"
                        % (part, ", ".join(sorted(MODULE_PADS))))

    for sig in signals:
        name = sig.get("name", "(unnamed)")
        gpio = sig.get("gpio")
        pin = "GPIO%s" % gpio

        if not isinstance(gpio, int) or gpio not in VALID_GPIOS:
            errors.append("%s (%s): GPIO does not exist on the ESP32-S3; valid GPIOs are 0-21 and 26-48 "
                          "[documented, datasheet §2]" % (name, gpio))
            continue

        taken = False
        if module.get("embedded_flash", True) and gpio in FLASH_PINS:
            taken = True
            errors.append("%s %s: taken by the embedded flash (%s); not usable [documented, datasheet §2.6]"
                          % (name, pin, FLASH_PINS[gpio]))
        if psram == "octal" and gpio in OCTAL_PSRAM_PINS:
            taken = True
            errors.append("%s %s: taken by octal PSRAM on this module (%s); not usable "
                          "[documented, datasheet §2.3.4]" % (name, pin, OCTAL_PSRAM_PINS[gpio]))
        if pads is not None and gpio not in pads and not taken:
            errors.append("%s %s: has no pad on the %s, whose pads are GPIO0-21 and 35-48; it cannot be wired "
                          "[documented, module datasheet v1.8, table 3-1]" % (name, pin, part.upper()))
        if module.get("vdd_spi_1v8") and gpio in VDD_SPI_1V8_PINS:
            errors.append("%s %s: works at 1.8 V on this VDD_SPI=1.8 V module (%s); not usable for 3.3 V logic "
                          "[documented, datasheet §2.6 note]" % (name, pin, VDD_SPI_1V8_PINS[gpio]))
        if xtal32 and gpio in XTAL32_PINS:
            errors.append("%s %s: carries the external 32 kHz crystal (%s); not usable "
                          "[documented, datasheet §2]" % (name, pin, XTAL32_PINS[gpio]))
        if native_usb and gpio in USB_PINS:
            errors.append("%s %s: carries native USB (%s); free it or turn native_usb off "
                          "[documented, datasheet §2]" % (name, pin, USB_PINS[gpio]))
        elif not native_usb and gpio in USB_PINS:
            warnings.append("%s %s: is the USB D-/D+ pin and native_usb is off; confirm this is wanted"
                            % (name, pin))

        if sig.get("dir") not in DIRECTIONS:
            errors.append("%s %s: 'dir' must be one of %s"
                          % (name, pin, ", ".join(DIRECTIONS)))
        if sig.get("wake") and gpio not in RTC_GPIOS:
            errors.append("%s %s: deep-sleep wake needs an RTC pin (GPIO0-21) [documented, datasheet table 2-6]"
                          % (name, pin))

        if sig.get("analog"):
            low, high = ADC_START_BAND
            volts = sig.get("volts_at_start")
            if gpio not in ADC1_PINS | ADC2_PINS:
                errors.append("%s %s: is marked analog, but only GPIO1-20 have an ADC [documented, datasheet §2.3.3]"
                              % (name, pin))
            elif gpio in ADC2_PINS and cfg.get("wifi", True):
                errors.append("%s %s: is on ADC2, which does not work while Wi-Fi runs; use GPIO1-10 "
                              "[documented, datasheet §2.3.4]" % (name, pin))
            if volts is None:
                warnings.append("%s %s: say in 'volts_at_start' which voltage it can have in the first 5 ms; it must be "
                                "at most %.1f V or above %.1f V [documented, guidelines v1.9]" % (name, pin, low, high))
            elif min(volts) <= high and max(volts) > low:
                errors.append("%s %s: has %.2f to %.2f V in the first 5 ms, inside the forbidden %.1f to %.1f V; power "
                              "that circuit after the start, or change its divider [documented, guidelines v1.9]"
                              % (name, pin, min(volts), max(volts), low, high))

        if gpio in STRAPPING:
            warnings.append("%s %s: is a strapping pin - %s. After reset the latch frees the pin for normal IO, "
                            "but its level at reset must not break the boot; write the reason in 'notes' "
                            "[documented, datasheet §3]" % (name, pin, STRAPPING[gpio]))
        if gpio in JTAG_PINS:
            warnings.append("%s %s: is a default JTAG pin (%s); reusing it drops that JTAG connection "
                            "(eFuse-selectable) [documented, datasheet §2]" % (name, pin, JTAG_PINS[gpio]))
        if gpio in GLITCH_HIGH and not (native_usb and gpio in USB_PINS):
            warnings.append("%s %s: drives high at power-up (%s), before any firmware runs; an enable or "
                            "sleep line here could fire; write the reason in 'notes' [documented, datasheet "
                            "table 2-2]" % (name, pin, GLITCH_HIGH[gpio]))
        elif gpio in GLITCH_LOW:
            infos.append("%s %s: drives low for about 60 us at power-up [documented, datasheet table 2-2]"
                         % (name, pin))
        if uart0_console and gpio in UART0_PINS and sig.get("function") != UART0_PINS[gpio]:
            warnings.append("%s %s: is the UART0 console pin (%s) and uart0_console is on; reusing it moves or "
                            "loses the console [documented, datasheet §2]" % (name, pin, UART0_PINS[gpio]))

        analog = ("ADC1 channel %d" % (gpio - 1) if gpio in ADC1_PINS else
                  "ADC2 channel %d" % (gpio - 11) if gpio in ADC2_PINS else None)
        if analog:
            touch = ", touch" if gpio in TOUCH_PINS else ""
            infos.append("%s %s: also an analog pin (%s%s)" % (name, pin, analog, touch))

    claimed = {}
    for sig in signals:
        gpio = sig.get("gpio")
        if isinstance(gpio, int) and gpio in VALID_GPIOS:
            claimed.setdefault(gpio, []).append(sig.get("name", "(unnamed)"))
    for gpio, names in sorted(claimed.items()):
        if len(names) > 1:
            errors.append("%s: claimed by %s; no pin is used twice [freeze gate step 1]"
                          % (("GPIO%d" % gpio), " and ".join(names)))

    interrupts = [s.get("name", "(unnamed)") for s in signals if s.get("interrupt")]
    infos.append("%d signal(s) use interrupts; the ESP32-S3 has no shared external-interrupt lines: every GPIO "
                 "is its own interrupt source, so the v2 'shared EXTI line' class is vacuous here "
                 "[documented, ESP-IDF S3 GPIO docs]" % len(interrupts))
    infos.append("the ESP32-S3 has no input-only pins (unlike the ESP32's GPIO34-39); that v2 check class is "
                 "vacuous here and is not applied [documented, ESP-IDF S3 GPIO docs]")
    return errors, warnings, infos


# --- the negative cases: skill-self-maintenance wants a check seen to fail --
def base_map():
    return {
        "board": "self-test",
        "module": {"part": "esp32-s3-wroom-1", "psram": "quad", "vdd_spi_1v8": False, "embedded_flash": True},
        "native_usb": True, "uart0_console": True, "external_32k_xtal": False,
        "signals": [{"name": "good-pin", "gpio": 4, "dir": "in"}],
    }


def with_signal(cfg, **kw):
    cfg["signals"] = list(cfg["signals"]) + [dict(name=kw.pop("name", "probe"), **kw)]
    return cfg


CASES = [
    ("a clean map passes",            base_map(),                                              "ok",   None),
    ("nonexistent GPIO is an error",  with_signal(base_map(), gpio=22, dir="in"),              "error", "does not exist"),
    ("a flash pin is an error",       with_signal(base_map(), gpio=30, dir="out"),             "error", "embedded flash"),
    ("a pin with no module pad is an error", with_signal(base_map(), gpio=33, dir="in"),       "error", "has no pad"),
    ("an unknown module warns",       dict(base_map(), module=dict(base_map()["module"], part="esp32-s3-mystery")),
                                                                                               "ok",   "no pad table"),
    ("octal PSRAM pin is an error",   dict(base_map(), module=dict(base_map()["module"], psram="octal"),
                                           signals=[{"name": "probe", "gpio": 35, "dir": "in"}]), "error", "octal PSRAM"),
    ("a 1.8 V-variant pin is an error", dict(base_map(), module=dict(base_map()["module"], vdd_spi_1v8=True),
                                           signals=[{"name": "probe", "gpio": 47, "dir": "out"}]), "error", "1.8 V"),
    ("a crystal pin is an error",     dict(base_map(), external_32k_xtal=True,
                                           signals=[{"name": "probe", "gpio": 15, "dir": "in"}]), "error", "32 kHz crystal"),
    ("a USB pin is an error",         with_signal(base_map(), gpio=19, dir="io"),              "error", "native USB"),
    ("a pin used twice is an error",  with_signal(dict(base_map(), signals=[{"name": "a", "gpio": 8, "dir": "in"}]),
                                                  name="b", gpio=8, dir="out"),                 "error", "no pin is used twice"),
    ("a wrong direction is an error", with_signal(base_map(), gpio=5, dir="sideways"),         "error", "'dir' must be one of"),
    ("wake on a non-RTC pin is an error", with_signal(base_map(), gpio=38, dir="in", wake=True), "error", "RTC pin"),
    ("a strapping pin only warns",    with_signal(base_map(), gpio=46, dir="in"),              "ok",   "strapping pin"),
    ("a JTAG pin only warns",         with_signal(base_map(), gpio=39, dir="io"),              "ok",   "JTAG"),
    ("a high power-up glitch warns",  with_signal(base_map(), gpio=18, dir="out"),             "ok",   "drives high at power-up"),
    ("a joystick at rest is an error", with_signal(base_map(), gpio=5, dir="in", analog=True, volts_at_start=[1.65, 1.65]),
                                                                                               "error", "first 5 ms"),
    ("half the battery is an error",  with_signal(base_map(), gpio=5, dir="in", analog=True, volts_at_start=[1.5, 2.1]),
                                                                                               "error", "first 5 ms"),
    ("a third of the battery passes", with_signal(base_map(), gpio=5, dir="in", analog=True, volts_at_start=[1.0, 1.4]),
                                                                                               "ok",   None),
    ("an unknown start voltage warns", with_signal(base_map(), gpio=5, dir="in", analog=True), "ok",   "volts_at_start"),
    ("ADC2 beside Wi-Fi is an error", with_signal(base_map(), gpio=11, dir="in", analog=True, volts_at_start=[0, 1]),
                                                                                               "error", "ADC2"),
    ("analog on a digital pin is an error", with_signal(base_map(), gpio=38, dir="in", analog=True, volts_at_start=[0, 1]),
                                                                                               "error", "only GPIO1-20"),
    ("a UART0 pin only warns",        with_signal(base_map(), gpio=43, dir="out", function="pwm"), "ok", "UART0 console"),
]


def self_test():
    print("%-4s %-34s %s" % ("PASS", "case", "checked"))
    failed = 0
    for label, cfg, want, needle in CASES:
        errors, warnings, _ = check_map(cfg)
        all_text = "\n".join(errors + warnings)
        got = "ok" if not errors else "error"
        ok = got == want and (needle is None or needle in all_text)
        failed += not ok
        detail = "" if needle is None else ("rule matched: " + needle if ok else "rule MISSING: " + needle)
        print("%-4s %-34s %s" % ("PASS" if ok else "FAIL", label, detail))
    print("%d case(s), %d failed" % (len(CASES), failed))
    return 1 if failed else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("map", nargs="?", help="the pin-map JSON to check")
    ap.add_argument("--self-test", action="store_true", help="run the negative cases and exit")
    args = ap.parse_args()
    if args.self_test:
        sys.exit(self_test())
    if not args.map:
        ap.error("give a pin-map JSON (or --self-test)")
    try:
        with open(args.map, encoding="utf-8") as f:
            cfg = json.load(f)
    except (OSError, ValueError) as e:
        sys.exit("could not read the map: %s" % e)

    errors, warnings, infos = check_map(cfg)
    for line in errors:
        print("ERROR  " + line)
    for line in warnings:
        print("WARN   " + line)
    for line in infos:
        print("note   " + line)
    print("\n%d error(s), %d warning(s)" % (len(errors), len(warnings)))
    if warnings:
        print("Warnings are allowed, but each must be written down with its reason before the "
              "schematic is opened (the freeze gate's spirit; the map's 'notes' fields should carry them).")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
