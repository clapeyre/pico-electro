from machine import Pin, ADC
import uasyncio as asyncio
from lib.aswitch import Pushbutton
from lib.mfrc522 import MFRC522, uidToString
from lib.ws2812 import WS2812
import utime as time


class LED:
    def __init__(self, pin):
        self.pin = pin

    def __call__(self):
        return self.pin.value()

    def on(self):
        self.pin.value(0)

    def off(self):
        self.pin.value(1)

    def toggle(self):
        self.pin.value(int(not self()))


def lvl(rgb):
    intensity = ADC(28).read_u16() / 65536
    return [int(i * intensity) for i in rgb]


class Hardware:
    _pin_led_strip = 1
    _button_pins = (16, 18, 20)
    _button_names = "left center right".split()
    _button_LED_pins = (17, 19, 21)
    _LED_strip_pin = 1

    OFF = [0, 0, 0]
    RED = [255, 0, 0]
    GREEN = [0, 255, 0]
    BLUE = [0, 0, 255]
    YELLOW = [255, 255, 0]
    ORANGE = [255, 128, 0]
    MAGENTA = [255, 0, 255]
    WHITE = [255, 255, 255]

    def __init__(self):
        self.led_strip = WS2812(Pin(self._LED_strip_pin, Pin.OUT), 8)
        self.buttons = {
            name: Pushbutton(Pin(pin, Pin.IN, Pin.PULL_DOWN))
            for name, pin in zip(self._button_names, self._button_pins)
        }
        self.but_leds = {
            name: LED(Pin(pin, Pin.OUT))
            for name, pin in zip(self._button_names, self._button_LED_pins)
        }
        self.reset_flags()

        for key, but in self.buttons.items():
            but.press_func(self._press, (key,))
            but.release_func(self._release, (key,))

        self.current_rfid = None
        asyncio.create_task(self.detect_rfid())

    def _press(self, key):
        self.pressed_flag[key] = True

    def _release(self, key):
        self.released_flag[key] = True

    def reset_pressed_flags(self):
        self.pressed_flag = {name: False for name in self._button_names}

    def reset_released_flags(self):
        self.released_flag = {name: False for name in self._button_names}

    def reset_flags(self):
        self.reset_pressed_flags()
        self.reset_released_flags()

    def leds_off(self):
        self.led_strip.write_all(self.OFF)

    @property
    def pressed(self):
        return [key for key in self.pressed_flag if self.pressed_flag[key]]

    @property
    def released(self):
        return [key for key in self.released_flag if self.released_flag[key]]

    async def detect_rfid(self):
        rdr = MFRC522(sck=2, mosi=3, miso=4, rst=6, cs=5)

        DEBOUNCE_TIME = 1500  # ms
        debounce_timer = None
        state = 0  # 0: no card. 1: card

        err_counter = 0

        print("Reading RFID")
        while True:
            # tick = time.ticks_ms()
            (stat, tag_type) = rdr.request(rdr.REQIDL)
            # print(f"rdr request time: {time.ticks_diff(time.ticks_ms(), tick)} ms")
            if stat == rdr.OK:
                if state:
                    if debounce_timer is not None:
                        debounce_timer = None
                        print("seeing card, setting debounce timer to None")
                else:
                    print("RFID Card detected")
                    # tick = time.ticks_ms()
                    (stat, uid) = rdr.SelectTagSN()
                    # print(f"select tag time: {time.ticks_diff(time.ticks_ms(), tick)} ms")
                    if stat == rdr.OK:
                        state = 1
                        self.current_rfid = uidToString(uid)
                        print("Id:", self.current_rfid)
                    else:
                        print("RFID: Authentication error")

            else:
                err_counter += 1
                if state:
                    if debounce_timer is None:
                        debounce_timer = time.ticks_ms()
                    if time.ticks_diff(time.ticks_ms(), debounce_timer) > DEBOUNCE_TIME:
                        debounce_timer = None
                        print(f"No RFID card detected (code {stat})")
                        print(err_counter)
                        self.current_rfid = None
                        state = 0

            await asyncio.sleep_ms(300)
