import time
import board
import digitalio
import analogio
import rotaryio
import usb_hid
from adafruit_hid.keyboard import Keyboard
from adafruit_hid.keycode import Keycode
from adafruit_hid.consumer_control import ConsumerControl
from adafruit_hid.consumer_control_code import ConsumerControlCode

kbd = Keyboard(usb_hid.devices)
cc = ConsumerControl(usb_hid.devices)

sw_pins = [
    board.GP0, board.GP1, board.GP2,
    board.GP3, board.GP4, board.GP5,
    board.GP6, board.GP7, board.GP8,
]
keys = [
    Keycode.ONE, Keycode.TWO, Keycode.THREE,
    Keycode.FOUR, Keycode.FIVE, Keycode.SIX,
    Keycode.SEVEN, Keycode.EIGHT, Keycode.NINE,
]

sws = []
for p in sw_pins:
    pin = digitalio.DigitalInOut(p)
    pin.direction = digitalio.Direction.INPUT
    pin.pull = digitalio.Pull.UP
    sws.append(pin)

prev_sw = [True] * 9

enc = rotaryio.IncrementalEncoder(board.GP10, board.GP11)
last_enc = enc.position

enc_sw = digitalio.DigitalInOut(board.GP12)
enc_sw.direction = digitalio.Direction.INPUT
enc_sw.pull = digitalio.Pull.UP
prev_enc_sw = True

pot1 = analogio.AnalogIn(board.GP26)
pot2 = analogio.AnalogIn(board.GP27)
last_p1 = -1
last_p2 = -1

while True:
    for i in range(9):
        now = sws[i].value
        if not now and prev_sw[i]:
            kbd.press(keys[i])
        elif now and not prev_sw[i]:
            kbd.release(keys[i])
        prev_sw[i] = now

    pos = enc.position
    if pos != last_enc:
        diff = pos - last_enc
        code = ConsumerControlCode.VOLUME_INCREMENT if diff > 0 else ConsumerControlCode.VOLUME_DECREMENT
        for _ in range(abs(diff)):
            cc.send(code)
        last_enc = pos

    btn = enc_sw.value
    if not btn and prev_enc_sw:
        cc.send(ConsumerControlCode.MUTE)
    prev_enc_sw = btn

    p1 = pot1.value * 100 // 65535
    p2 = pot2.value * 100 // 65535

    if abs(p1 - last_p1) >= 2:
        last_p1 = p1
        print("POT1:", p1)

    if abs(p2 - last_p2) >= 2:
        last_p2 = p2
        print("POT2:", p2)

    time.sleep(0.01)