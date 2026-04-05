from machine import Pin, I2C
from bmp280 import BMP280
from utime import sleep

i2c = I2C(0, sda=Pin(0), scl=Pin(1), freq=100000)

bmp = BMP280(i2c, addr=0x76)

while True:
    print("Temp:", bmp.temperature)
    print("Pressure:", bmp.pressure)
    sleep(1)