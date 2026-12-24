# Build an SO-101 arm

Print the parts of the arm, screw in its servos and fix it to the table.

<!-- index:start -->
| Tool | Why | Budget | Good | Pro |
|---|---|---|---|---|
| [Enclosed FDM printer](../../3d-printing/README.md#enclosed-fdm-printer) | Prints the frame of both arms | [P1S](../../3d-printing/fdm-printer.md) [$349](https://us.store.bambulab.com/products/p1s) | [Q2](../../3d-printing/fdm-printer.md) [$449](https://us.qidi3d.com/products/qidi-q2) | [Q2](../../3d-printing/fdm-printer.md) [$449](https://us.qidi3d.com/products/qidi-q2) |
| [PLA](../../3d-printing/README.md#pla) | The plastic of the frame | [Panchroma Basic PLA, 1 kg, black](../../3d-printing/fdm-printer.md) [$16.49](https://shop.polymaker.com/products/panchroma-pla) | [PLA Pro, 1 kg](../../3d-printing/fdm-printer.md) [$23.99](https://shop.polymaker.com/products/polymaker-pla-pro) | [PLA Pro, 1 kg](../../3d-printing/fdm-printer.md) [$23.99](https://shop.polymaker.com/products/polymaker-pla-pro) |
| [Precision screwdrivers](../../hand-tools/README.md#precision-screwdrivers) | The servos and their horns are held by small screws | [Moray Driver Kit](https://www.sparkfun.com/ifixit-moray-driver-kit.html) [$19.95](https://www.sparkfun.com/ifixit-moray-driver-kit.html) | [Mako Driver Kit](https://www.ifixit.com/products/mako-driver-kit-64-precision-bits) [$39.95](https://www.ifixit.com/products/mako-driver-kit-64-precision-bits) | [Mako Driver Kit](https://www.ifixit.com/products/mako-driver-kit-64-precision-bits) [$39.95](https://www.ifixit.com/products/mako-driver-kit-64-precision-bits) |
| [Cutters, pliers and tweezers](../../hand-tools/README.md#cutters-pliers-and-tweezers) | Takes the supports off the printed parts | [CHP-170](https://www.sparkfun.com/flush-cutters-hakko.html) [$7.25](https://www.adafruit.com/product/152)<br>[Simple pliers (146)](https://www.adafruit.com/product/146) [$3](https://www.adafruit.com/product/146)<br>[Tweezers, curved, ESD safe (10602)](https://www.sparkfun.com/tweezers-curved-esd-safe.html) [$4.75](https://www.sparkfun.com/tweezers-curved-esd-safe.html) | [CHP-170](https://www.sparkfun.com/flush-cutters-hakko.html) [$7.25](https://www.adafruit.com/product/152)<br>[PN-2002 flat pliers](https://www.adafruit.com/product/1368) [$14.95](https://www.adafruit.com/product/1368)<br>[Precision Tweezers Set](https://www.ifixit.com/products/precision-tweezers-set) [$11.95](https://www.ifixit.com/products/precision-tweezers-set) | [CHP-170](https://www.sparkfun.com/flush-cutters-hakko.html) [$7.25](https://www.adafruit.com/product/152)<br>[PN-2002 flat pliers](https://www.adafruit.com/product/1368) [$14.95](https://www.adafruit.com/product/1368)<br>[Precision Tweezers Set](https://www.ifixit.com/products/precision-tweezers-set) [$11.95](https://www.ifixit.com/products/precision-tweezers-set) |
| [Clamps](../../hand-tools/README.md#clamps) | An arm that is not held to the table tips over when it reaches out | [Mini One-Handed Bar Clamps, 4 pieces (77158)](https://www.rockler.com/rockler-mini-one-handed-bar-clamps-4-pack) [$14.99](https://www.rockler.com/rockler-mini-one-handed-bar-clamps-4-pack) | [4 inch Mini F-Style Clamps, 4 pieces (73196)](https://www.rockler.com/rockler-4-mini-f-style-clamps-4-pack) [$23.99](https://www.rockler.com/rockler-4-mini-f-style-clamps-4-pack) | [4 inch Mini F-Style Clamps, 4 pieces (73196)](https://www.rockler.com/rockler-4-mini-f-style-clamps-4-pack) [$23.99](https://www.rockler.com/rockler-4-mini-f-style-clamps-4-pack) |
| [Multimeter](../../measuring/README.md#multimeter) | Shows whether the supply gives 5 V or 12 V, before the wrong one kills the servos | [A875 Smart Digital Multimeter](../../measuring/multimeter.md) [$27.95](https://www.sparkfun.com/artech-smart-digital-multimeter-a875.html) | [BM235, EEVblog edition](../../measuring/multimeter.md) [$125](https://eevblog.store/products/eevblog-bm235-multimeter) | [87V](../../measuring/multimeter.md) [$579.99](https://www.fluke.com/en-us/product/electrical-testing/digital-multimeters/fluke-87v) |
| **Sum** |  | **$443.38, 2026-12-25** | **$696.08, 2026-12-25** | **$1,151.07, 2026-12-25** |

A sum is added up from the prices of its picks, without shipping and tax, each read on its day. Where a tool has no pick of a level, the nearest cheaper one counts, or else the next dearer one.

**Not in the sum:** The parts of the arm itself: servos, adapter boards, cables and power supplies. The page of the SO-101 has the list. The sum has one spool of plastic.
<!-- index:end -->

## Before you buy

- **You may not need a printer.** The parts of the arm can be ordered from a printing service or with a kit: [SO-101](../../../robots/so-101.md#cost-and-bom).
  Then this set is a screwdriver, cutters, clamps and a meter.
- **5 V or 12 V: measure before you plug in.** The arm is built with servos for 7.4 V on a 5 V supply, or with servos for 12 V. The plugs can look the
  same. That is why a [multimeter](../../measuring/multimeter.md) is in this set.
- **The printers fit.** The files need a bed of 220 x 220 mm, and both printers have more. With 110 or 230 V both work, but the Q2 comes in two versions.
- **The PLA.** Its builders ask for "PLA+". The PLA Pro is of that kind; the cheap one is for the covers and for the first try.
- **Four clamps are in one pack:** two for each arm.
- **Then read** [the printer and its air](../../3d-printing/fdm-printer.md), and choose the arm itself with
  [Choose a low-cost arm](../../../guides/choose-a-low-cost-arm.md).
