# PicoElectro

An interactive RFID-based learning system built on the Raspberry Pi Pico, featuring programmable cards that trigger different educational demonstrations.

## Overview

PicoElectro uses RFID cards to launch different interactive applications on a Raspberry Pi Pico. Each card triggers a unique program that demonstrates different concepts using buttons, LEDs, and interactive feedback.

## Features

- **Card-based app switching**: Simply scan a card to load its corresponding application
- **Interactive learning**: Three physical buttons and 8 RGB LEDs provide immediate feedback
- **Multiple applications**: Four different cards (expandable) with unique functions:
  - **Card 01**: Button-to-LED mapping demonstration
  - **Card 02**: Binary counter with increment/decrement controls
  - **Card 03**: Logic gates demonstration (NOT, AND, OR, XOR, NAND, NOR, XNOR)
  - **Card 04**: Multi-input logic gates (3-input AND, OR, XOR)
- **Easy exit**: Hold the center button for 3 seconds to return to REPL

## Hardware Requirements

### Components
- Raspberry Pi Pico (RP2040)
- MFRC522 RFID reader module
- WS2812/NeoPixel RGB LED strip (8 LEDs)
- 3 push buttons with LEDs
- RFID cards (MIFARE Classic or compatible)
- Potentiometer (for LED brightness control, pin 28)

### Pin Mapping

| Component | Pin |
|-----------|-----|
| **RFID (MFRC522)** | |
| SCK | GP2 |
| MOSI | GP3 |
| MISO | GP4 |
| CS | GP5 |
| RST | GP6 |
| **LED Strip (WS2812)** | |
| Data | GP1 |
| **Buttons** | |
| Left Button | GP16 |
| Left LED | GP17 |
| Center Button | GP18 |
| Center LED | GP19 |
| Right Button | GP20 |
| Right LED | GP21 |
| **Brightness Control** | |
| Potentiometer | GP28 (ADC2) |

## Software Requirements

- MicroPython firmware for Raspberry Pi Pico
- Thonny IDE or similar tool for uploading code

## Installation

1. **Flash MicroPython** to your Raspberry Pi Pico:
   - Download the latest MicroPython firmware from [micropython.org](https://micropython.org/download/rp2-pico/)
   - Hold the BOOTSEL button while connecting the Pico to your computer
   - Drag and drop the `.uf2` file to the RPI-RP2 drive

2. **Upload the code**:
   - Connect your Pico to your computer
   - Using Thonny or your preferred tool, upload all files from the `src/` directory to your Pico
   - Maintain the directory structure: `lib/` folder should contain the library files

3. **Wire the hardware** according to the pin mapping above

4. **Program your RFID cards**:
   - The default card IDs are hardcoded in `main.py`:
     - Card 01: `0100706676E953`
     - Card 02: `010070667D2A53`
     - Card 03: `0100706698E953`
     - Card 04: `010070667A6753`
   - You can modify these IDs in `main.py` or read your card IDs using the RFID reader

## Usage

1. Power on the Pico
2. Place an RFID card on the reader
3. The corresponding application will launch automatically
4. Interact with the buttons and observe the LED feedback
5. Remove the card to stop the application
6. Hold the center button for 3 seconds (no card present) to exit to REPL

## Project Structure

```
PicoElectro/
├── src/                    # MicroPython source code
│   ├── main.py            # Main entry point and card routing
│   ├── hardware.py        # Hardware abstraction layer
│   ├── card_01.py         # Button/LED mapping app
│   ├── card_02.py         # Binary counter app
│   ├── card_03.py         # Logic gates demo (2-input)
│   ├── card_04.py         # Logic gates demo (3-input)
│   └── lib/               # Third-party libraries
│       ├── aswitch.py     # Async button handling
│       ├── mfrc522.py     # RFID reader driver
│       └── ws2812.py      # LED strip driver
├── docs/                  # Documentation and designs
│   ├── cards/             # Printable card PDFs
│   └── cad/               # CAD files for enclosure
└── README.md
```

## Physical Build

The `docs/` folder contains:
- **Card designs** (`docs/cards/`): Printable PDFs for each card showing what they do
- **CAD files** (`docs/cad/`): DXF and PDF files for laser cutting an enclosure

## Adding New Cards

1. Create a new Python file (e.g., `card_05.py`) in the `src/` directory
2. Implement an async function `app_card_05(h)` that takes the hardware instance
3. Add the card's RFID to the `CARD_IDS` dictionary in `main.py`
4. Upload the new files to your Pico

Example:
```python
# card_05.py
import uasyncio as asyncio
from hardware import lvl

async def app_card_05(h):
    while True:
        # Your app logic here
        await asyncio.sleep(0)
```

## Credits

### Third-Party Libraries
- **aswitch.py**: Async switch library by Peter Hinch
- **mfrc522.py**: MFRC522 RFID reader driver
- **ws2812.py**: WS2812/NeoPixel driver for RP2040

## License

MIT

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new card applications
- Improve documentation
- Submit pull requests

## Author

Corentin J. Lapeyre

