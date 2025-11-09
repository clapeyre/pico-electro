import uasyncio as asyncio
from hardware import lvl


async def app_card_01(h):
    # h is the shared Hardware instance passed from main()
    LEDS_LEFT = (5, 6, 7)
    LEDS_CENTER = (3, 4)
    LEDS_RIGHT = (0, 1, 2)

    COLOR_LEFT = h.RED
    COLOR_CENTER = h.YELLOW
    COLOR_RIGHT = h.GREEN

    for led in h.but_leds.values():
        led.off()
    for i in range(8):
        h.led_strip[i] = h.OFF
    for i in LEDS_CENTER:
        h.led_strip[i] = lvl(COLOR_CENTER)
    h.led_strip.write()

    while True:
        if h.pressed:
            for key in h.pressed:
                h.but_leds[key].on()
                print(f"{key} pressed")

        if h.released:
            for key in h.released:
                h.but_leds[key].off()

        if "left" in h.pressed:
            for i in LEDS_LEFT:
                h.led_strip[i] = lvl(COLOR_LEFT)

        if "left" in h.released:
            for i in LEDS_LEFT:
                h.led_strip[i] = h.OFF

        if "center" in h.pressed:
            for i in LEDS_CENTER:
                h.led_strip[i] = h.OFF

        if "center" in h.released:
            for i in LEDS_CENTER:
                h.led_strip[i] = lvl(COLOR_CENTER)

        if "right" in h.pressed:
            for i in LEDS_RIGHT:
                h.led_strip[i] = lvl(COLOR_RIGHT)

        if "right" in h.released:
            for i in LEDS_RIGHT:
                h.led_strip[i] = h.OFF

        h.led_strip.write()
        h.reset_flags()

        await asyncio.sleep(0)
