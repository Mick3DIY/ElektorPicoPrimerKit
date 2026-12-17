# Elektor Pico Primer Kit in CircuitPython (micro servo motor with push buttons example)
# GitHub project : https://github.com/Mick3DIY/ElektorPicoPrimerKit
# Raspberry Pi Pico : https://www.raspberrypi.com/products/raspberry-pi-pico/
# Documentation, tutorials : https://projects.raspberrypi.org
# CircuitPython : https://learn.adafruit.com/welcome-to-circuitpython
# Thonny IDE : https://thonny.org

# Common file for the TFT LCD screen
import tft_display

# https://docs.circuitpython.org/en/latest/shared-bindings/board/
import board

# https://docs.circuitpython.org/en/latest/shared-bindings/digitalio/
from digitalio import DigitalInOut, Direction, Pull

# https://docs.circuitpython.org/en/latest/shared-bindings/pwmio/
import pwmio

# https://docs.circuitpython.org/projects/motor/en/latest/index.html
# Don't forget to install this folder in the Pico "/lib" folder
from adafruit_motor import servo

# https://docs.circuitpython.org/en/latest/shared-bindings/time/
import time

# Initialize the screen
display, splash = tft_display.init_display(
    "Servo motor test\nwith push buttons",
    bg_color=tft_display.TFT_RED,
    text_color=tft_display.TFT_WHITE,
    text_scale=1,
)

# From the schematic, the buttons, LEDs pins are made with +3,3V (sinking method) by default
# They turns ON when the pin is set to LOW !
# Buttons K1 -> K3
button_K1 = DigitalInOut(board.GP2)
button_K1.direction = Direction.INPUT
button_K1.pull = Pull.UP
button_K2 = DigitalInOut(board.GP3)
button_K2.direction = Direction.INPUT
button_K2.pull = Pull.UP
button_K3 = DigitalInOut(board.GP22)
button_K3.direction = Direction.INPUT
button_K3.pull = Pull.UP
# Micro servo motor on GP16 (CN6)
servo_pwm = pwmio.PWMOut(board.GP16, duty_cycle=2**15, frequency=50)
# Pulses from servo motor documentation
servo = servo.Servo(servo_pwm, min_pulse=500, max_pulse=2400)

try:
    while True:
        step_delay = 0.25
        if not button_K1.value:
            print("Setting angle to 0 degree")
            tft_display.show_text(splash, "Setting\nto 0°")
            servo.angle = 0
        if not button_K2.value:
            print("Setting angle to 0 -> 180 degrees")
            for angle in range(0, 185, 5):  # 5 degrees per step
                servo.angle = angle
                tft_display.show_text(splash, f"Angle:\n{angle}°")
                time.sleep(step_delay)
        if not button_K3.value:
            print("Setting angle to 180 -> 0 degrees")
            for angle in range(180, -5, -5):
                servo.angle = angle
                tft_display.show_text(splash, f"Angle:\n{angle}°")
                time.sleep(step_delay)
except KeyboardInterrupt:
    pass
