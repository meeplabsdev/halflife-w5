from machine import Pin
import time

buttons = [Pin(n, Pin.IN, Pin.PULL_UP) for n in (0, 1, 2, 3)]

while True:
    for i, b in enumerate(buttons):
        if b.value() == 0:
            print("button", i, "pressed")
            time.sleep(0.1)
    time.sleep(0.01)