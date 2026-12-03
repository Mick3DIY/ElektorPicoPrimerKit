# Elektor Pico Primer Kit in CircuitPython (ultrasonic distance sensor example)
# GitHub project : https://github.com/Mick3DIY/ElektorPicoPrimerKit
# Raspberry Pi Pico : https://www.raspberrypi.com/products/raspberry-pi-pico/
# Documentation, tutorials : https://projects.raspberrypi.org
# CircuitPython : https://learn.adafruit.com/welcome-to-circuitpython
# Thonny IDE : https://thonny.org

# Common file for the TFT LCD screen
import tft_display

# https://docs.circuitpython.org/en/latest/shared-bindings/board/
import board

# https://github.com/adafruit/Adafruit_CircuitPython_HCSR04
# Don't forget to install this library (.mpy file) in the Pico "/lib" folder
from adafruit_hcsr04 import HCSR04

# https://docs.circuitpython.org/en/latest/shared-bindings/time/
import time

# Initialize the screen
display, splash = tft_display.init_display(
    "Ultrasonic distance\nsensor test",
    bg_color=tft_display.TFT_RED,
    text_color=tft_display.TFT_WHITE,
    text_scale=1,
)

# Ultrasonic distance sensor on GP16, GP17 (CN6)
sonar = HCSR04(trigger_pin=board.GP16, echo_pin=board.GP17)

try:
    while True:
        try:
            # Distance in cm
            print("Min:0", f"Dist: {sonar.distance:.1f}", "Max:140")  # Print for the Thonny IDE terminal
            tft_display.show_text(splash, f"Distance:\n{sonar.distance:.1f}")
        except RuntimeError:
            print("Retry reading!")  # If no value from the sensor
        time.sleep(0.25)
except KeyboardInterrupt:
    pass
