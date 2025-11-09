import uasyncio as asyncio
from hardware import Hardware
from card_01 import app_card_01
from card_02 import app_card_02
from card_03 import app_card_03
from card_04 import app_card_04


def set_global_exception():
    def _handle_exception(loop, context):
        import sys

        sys.print_exception(context["exception"])
        sys.exit()

    loop = asyncio.get_event_loop()
    loop.set_exception_handler(_handle_exception)


CARD_IDS = {
    "0100706676E953": app_card_01,
    "010070667D2A53": app_card_02,
    "0100706698E953": app_card_03,
    "010070667A6753": app_card_04,
}


async def main():
    set_global_exception()
    h = Hardware()
    h.leds_off()
    # Turn off all button LEDs at start
    for led in h.but_leds.values():
        led.off()

    state = None
    escape_counter = 0  # Counter for center button hold (increments every 50ms)
    STAGE1_THRESHOLD = 30  # 1.5 seconds (30 * 50ms)
    STAGE2_THRESHOLD = 60  # 3.0 seconds (60 * 50ms)

    while True:
        # Physical escape: hold center button sequence (only when no card present)
        if state is None:
            if h.buttons["center"].rawstate():
                escape_counter += 1

                if escape_counter < STAGE1_THRESHOLD:
                    # Stage 1 (0-1.5s): LED stays off
                    h.but_leds["center"].off()
                elif escape_counter < STAGE2_THRESHOLD:
                    # Stage 2 (1.5-3s): Blink quickly (toggle every 100ms = 2 cycles)
                    if (escape_counter % 2) == 0:
                        h.but_leds["center"].toggle()
                elif escape_counter == STAGE2_THRESHOLD:
                    # Stage 3 (3s): Solid on, then exit to REPL
                    h.but_leds["center"].on()
                    print("\n*** CENTER BUTTON HELD - EXITING TO REPL ***")
                    h.leds_off()
                    for led in h.but_leds.values():
                        led.off()
                    return  # Exit to REPL
            else:
                # Button released - reset everything
                escape_counter = 0
                h.but_leds["center"].off()

        if state is None and h.current_rfid is not None:
            # Card detected and no game was running
            h.but_leds["center"].off()  # Turn off escape indicator
            escape_counter = 0  # Reset escape counter
            try:
                app = CARD_IDS[h.current_rfid]
            except KeyError:
                print(f"Unknown RFID key {h.current_rfid}")
            else:
                state = h.current_rfid
                task = asyncio.create_task(app(h))  # Pass hardware instance to app

        if state is not None and h.current_rfid is None:
            # Card no longer detected, stop game
            print("Card gone, stopping game...")
            task.cancel()
            try:
                await task
            except asyncio.CancelledError:
                pass
            state = None
            h.leds_off()
            # Turn off all button LEDs after game ends
            for led in h.but_leds.values():
                led.off()

        await asyncio.sleep_ms(50)


try:
    asyncio.run(main())
finally:
    print("Mainloop killed. Ctrl+D to restart")
