import uasyncio as asyncio
from hardware import lvl


async def app_card_04(h):
    # h is the shared Hardware instance passed from main()
    LED_AND = 6
    LED_OR = 4
    LED_XOR = 1

    COLOR = h.WHITE

    for led in h.but_leds.values():
        led.off()
    for i in range(8):
        h.led_strip[i] = h.OFF
    h.led_strip.write()

    while True:
        if h.pressed:
            for key in h.pressed:
                h.but_leds[key].on()
                print(f"{key} pressed")

        if h.released:
            for key in h.released:
                h.but_leds[key].off()

        if h.pressed or h.released:
            inputs = [
                h.buttons["left"](),
                h.buttons["center"](),
                h.buttons["right"](),
            ]
            h.led_strip[LED_AND] = (
                lvl(COLOR) if inputs[0] and inputs[1] and inputs[2] else h.OFF
            )
            h.led_strip[LED_OR] = (
                lvl(COLOR) if inputs[0] or inputs[1] or inputs[2] else h.OFF
            )
            h.led_strip[LED_XOR] = lvl(COLOR) if sum(inputs) == 1 else h.OFF

        h.led_strip.write()
        h.reset_flags()

        await asyncio.sleep(0)
