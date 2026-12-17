<picture>
    <img alt="MadeForRaspberryPiPico(forthebadge.com)" src="assets/made-for-raspberry-pi-pico.svg">
</picture>

# Elektor Pico Primer Kit

This bundle was originally sold (in 2021-2025) by [Elektor](https://www.elektor.com) and made by [Makerfabs](https://www.makerfabs.com) with MicroPython example codes.

![Elektor Pico Primer Kit](assets/Elektor_PicoPrimerKit.png "Credit : Elektor")

*Credit : Elektor*

This kit consist of a main board with a TFT LCD screen (1.44" ST7735 driver) for the Raspberry Pi Pico with the following accessories :

* 3 push buttons, 3 LEDs, 1 buzzer, 6 connectors (on the board)
* 1 slide potentiometer
* 1 magnetic relay (SRD-03VDC-SL-C 10A)
* 1 strip of 8 LEDs (WS2812)
* 1 Inertial Measure Unit (MPU6050) with 6 axes (accelerometer, gyroscope) and I2C communication (default address 0x68)
* 1 ultrasonic distance sensor (HC-SR04)
* 1 micro servo motor (SG90)
* 1 serial to WIFI (ESP module)
* 1 humidity and temperature sensor (DHT11)

This repository is an attempt to port **MicroPython codes to the CircuitPython environment** for educational projects.

## Printed Circuit Board (PCB) :

List of the connectors, pins, Pico GPIOs on the main board :

![Makerfabs](assets/Makerfabs_board.jpg "Credit : Makerfabs")

*Credit : Makerfabs*

| Connectors | Pin 1 | Pin 2 | Pin 3 | Pin 4 | Comment |
|:----------:|:-----:|:-----:|:-----:|:-----:|:-------:|
| `CN1`      | GP1   | GP0   | VCC   | GND   | |
| `CN2`      | GP7   | GP6   | VCC   | GND   | |
| `CN3`      | GP9   | GP8   | VCC   | GND   | Inertial Measure Unit (MPU6050) |
| `CN4`      | GP28  | GP27  | VCC   | GND   | |
| `CN5`      | GP26  | GP21  | VCC   | GND   | Potentiometer, magnetic relay |
| `CN6`      | GP16  | GP17  | VCC   | GND   | Strip LEDs (WS2812), distance sensor (HC-SR04), servo motor (SG90) |

| Buttons | GPIO | LEDs    | GPIO |  Buzzer  | GPIO |
|:-------:|:----:|:-------:|:----:|:--------:|:----:|
| `K1`    | GP2  | `LED1`  | GP18 | `BUZZER` | GP4  |
| `K2`    | GP3  | `LED2`  | GP19 |||
| `K3`    | GP22 | `LED3`  | GP20 |||

## Code :

Look at the [code](code/) folder to use CircuitPython (minimal) example codes. **Work In Progress !**

The original MicroPython codes from Elektor and Makerfabs are in the [archives](archives/) folder.

## TODO :

- [x] [tft] Add code for checking the TFT LCD screen
- [x] [tft][board] Add code for the push buttons, onboard LEDs, buzzer
- [x] [tft][ptr] Add code for the slide potentiometer
- [x] [tft][relay] Add code for the magnetic relay
- [x] [tft][leds] Add code for the strip LEDs
- [x] [tft][imu] Add code for the IMU (with pull-up resistors, to add)
- [x] [tft][dist] Add code for the distance sensor
- [x] [tft][servo] Add code for the servo motor
- [ ] [tft][wifi] Add code for the WIFI **WIP**
- [ ] [tft][dht11] Add code for the temperature sensor

## Documentation :

Raspberry Pi Pico series :
* https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html

Makerfabs :
* Shop : https://www.makerfabs.com/raspberry-pi-pico-primer-kit.html
* Common Wiki : https://wiki.makerfabs.com/Pico_W_Primer_Kit.html (Pico, Pico W)
* GitHub : https://github.com/Makerfabs/Pico_Primer_Kit

Useful software :
* Thonny IDE : https://thonny.org :ok_hand:

> [!NOTE]
> Big thanks to these different companies [Adafruit](https://www.adafruit.com), [Elektor](https://www.elektor.com), [Makerfabs](https://www.makerfabs.com), to all [Python](https://www.python.org/), [MicroPython](https://micropython.org), [CircuitPython](https://circuitpython.org) communities. :heart:

Happy coding & have fun ! :partying_face: