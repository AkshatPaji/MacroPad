# MacroPad

### Custom USB MacroPad

so basically, MacroPad is my attempt at making a small custom macro pad that can handle shortcuts and media controls without having to use the keyboard every time. it has 9 mechanical keys, a rotary encoder and 2 potentiometers, all connected to a Raspberry Pi Pico W.

the entire board was designed in KiCad, with a custom enclosure to go along with it.

## The idea

the idea was to build a compact input device with multiple controls in one place. the 9 keys handle keyboard inputs, the rotary encoder controls volume and mute, and the two potentiometers provide additional analog inputs.

## Design

the PCB is designed in KiCad around the Raspberry Pi Pico W.

the board includes:
- 9 mechanical key switches
- 1 rotary encoder with an integrated push button
- 2 rotary potentiometers
- Raspberry Pi Pico W

the enclosure was modelled separately using Onshape.

## Links

- **3D Case Design:** [Onshape](https://cad.onshape.com/documents/428738470c0b710f2948b551/w/bbe93a28f3f5e9dc5981026d/e/ec7b19dbd4d2597c81b9d2a0)
- **3D Printable Case:** `MacroPad Case.stl` (included in this repository)

## Firmware

the firmware is written in CircuitPython and uses the Adafruit HID library to communicate with the computer.

currently:
- the 9 keys send number inputs from 1 to 9.
- rotating the encoder controls system volume.
- pressing the encoder button sends a mute command.
- both potentiometers read analog values and print them to the serial console.

## BOM

| Designator | Component           | Qty    | Unit Price ($) | Total ($)    | Status       |
| ---------- | ------------------- | ------ | -------------- | ------------ | ------------ |
| A1         | Raspberry Pi Pico W | 5      | 12.8243        | 64.1215      | Available    |
| SW10       | ALPS EC11E18244AU   | 5      | 2.3577         | 11.7885      | Available    |
| RV1, RV2   | Omeg PC16BU         | 10     | 0.3980         | 3.9800       | Out of Stock |
| SW1–SW9    | Cherry MX Switch    | 45     | 0.6683         | 30.0735      | Out of Stock |
|            | **Total**           | **65** |                | **109.9635** |              |

minimal quantity in jlcpcb 


## How to open

want to take a look at the project or continue working on it? hehe dont :) its trash

pretty simple:

1. Download or clone this repository.
2. Make sure you have [KiCad](https://www.kicad.org/) installed.
3. Open the downloaded project folder.
4. Open `MacroPad.kicad_pro` in KiCad.
5. You can now explore the schematic and PCB layout.

for the 3D files:
- open `MacroPad.step` in FreeCAD or another CAD application to explore the model.
- open `MacroPad Case.stl` in your slicer to prepare the enclosure for 3D printing.
- alternatively, use the [Onshape model](https://cad.onshape.com/documents/428738470c0b710f2948b551/w/bbe93a28f3f5e9dc5981026d/e/ec7b19dbd4d2597c81b9d2a0) to view the case online.

for the firmware:
- install CircuitPython on the Raspberry Pi Pico W.
- connect the Pico W while holding BOOTSEL and copy the CircuitPython UF2 file to the `RPI-RP2` drive.
- once the board restarts, open the `CIRCUITPY` drive.
- copy `Firmware.py` to the drive and rename it to `code.py`.
- install the Adafruit CircuitPython HID library by copying the `adafruit_hid` folder into the Pico's `lib` directory.
- reconnect the board and it should start running.

## AI & Research

my approach was to first look things up on the web and then use AI whenever i needed a bit more help understanding something or debugging the firmware.

I Uused ai when i got stuck and google was no help and select the best componenet in kicad library as its ginornous(no enormous ginormous), not to generate the entire design. the actual project design and decisions are still mine.

## Time Tracking & Journal

i used **Lapse** to keep track of my work.

## Why?

i wanted to build a small peripheral of my own instead of relying on a regular keyboard for every shortcut. it was also a good way to experiment with PCB design, CircuitPython, USB HID and 3D modelling.

anyways, that's MacroPad. let's see what else i can add to it.
