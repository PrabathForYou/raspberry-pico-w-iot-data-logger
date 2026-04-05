import time
from machine import I2C, Pin
from bmp280 import BMP280 

i2c = I2C(0, scl=Pin(1), sda=Pin(0))
sensor = BMP280(i2c)

num_readings = 10
delay = 2 

print("Starting 10 timestamped sensor readings...\n")

for i in range(num_readings):
    timestamp = time.localtime()
    formatted_time = "{:02d}:{:02d}:{:02d}".format(timestamp[3], timestamp[4], timestamp[5])
    
    temperature = sensor.temperature  # in Celsius
    pressure = sensor.pressure / 100  # convert to hPa

    print(f"Reading {i+1} | Time: {formatted_time} | Temperature: {temperature:.2f} C | Pressure: {pressure:.2f} hPa")
    
    time.sleep(delay)

print("\nDone! 10 readings completed.")