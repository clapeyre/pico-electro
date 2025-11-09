import uasyncio as asyncio
from hardware import lvl


async def app_card_03(h):
    # h is the shared Hardware instance passed from main()
    # Logic gates demonstration

    COLOR = h.WHITE

    # Turn off all button LEDs and strip LEDs initially
    for led in h.but_leds.values():
        led.off()
    for i in range(8):
        h.led_strip[i] = h.OFF
    h.led_strip.write()

    while True:
        # Update button LEDs to show input state
        for key, but in h.but_leds.items():
            but.on() if h.buttons[key]() else but.off()

        left_state = h.buttons["left"]()
        center_state = h.buttons["center"]()
        right_state = h.buttons["right"]()

        # LED 7: left button (direct)
        h.led_strip[7] = lvl(COLOR) if left_state else h.OFF

        # LED 6: NOT left button
        h.led_strip[6] = lvl(COLOR) if not left_state else h.OFF

        # LED 5: left button AND center button
        h.led_strip[5] = lvl(COLOR) if (left_state and center_state) else h.OFF

        # LED 4: left button OR center button
        h.led_strip[4] = lvl(COLOR) if (left_state or center_state) else h.OFF

        # LED 3: left button XOR center button
        h.led_strip[3] = lvl(COLOR) if (left_state ^ center_state) else h.OFF

        # LED 2: left button NAND right button
        h.led_strip[2] = lvl(COLOR) if not (left_state and right_state) else h.OFF

        # LED 1: left button NOR right button
        h.led_strip[1] = lvl(COLOR) if not (left_state or right_state) else h.OFF

        # LED 0: left button XNOR right button
        h.led_strip[0] = lvl(COLOR) if not (left_state ^ right_state) else h.OFF

        h.led_strip.write()
        h.reset_flags()

        await asyncio.sleep_ms(50)
