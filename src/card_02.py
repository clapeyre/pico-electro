import uasyncio as asyncio
from hardware import lvl


async def app_card_02(h):
    # h is the shared Hardware instance passed from main()

    counter = 0
    BUTTON_VALUES = {"left": 16, "center": 1, "right": -1}

    for led in h.but_leds.values():
        led.on()

    while True:
        # Convert counter to binary, reverse so LED 0 = bit 0 (LSB), LED 7 = bit 7 (MSB)
        binary = f"{counter:08b}"
        for i in range(8):
            h.led_strip[i] = lvl(h.WHITE) if binary[7 - i] == "1" else h.OFF
        h.led_strip.write()

        if h.pressed:
            for key in h.pressed:
                h.but_leds[key].off()
                counter += BUTTON_VALUES[key]
                # Clamp counter to valid 8-bit range [0, 255]
                counter = max(0, min(255, counter))
                print(f"{key} pressed")

        if h.released:
            for key in h.released:
                h.but_leds[key].on()

        h.reset_flags()

        await asyncio.sleep(0)
