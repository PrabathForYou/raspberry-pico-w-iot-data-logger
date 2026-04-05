import network
import urequests
import time
from machine import Pin, I2C
from bmp280 import BMP280
import ujson

# Wi-Fi credentials
# ssid = "Spark"
# password = "11111111"

ssid = "Dialog 4G 930"
password = "7DF7BAd1"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)
while not wlan.isconnected():
    time.sleep(1)
print("Connected! IP:", wlan.ifconfig()[0])

i2c = I2C(0, scl=Pin(1), sda=Pin(0))
sensor = BMP280(i2c, addr=0x76)

def connect_wifi():
    if not wlan.isconnected():
        print("Reconnecting to Wi-Fi...")
        wlan.disconnect()
        wlan.connect(ssid, password)
        
        retry = 0
        while not wlan.isconnected() and retry < 10:
            time.sleep(1)
            retry += 1
        
        if wlan.isconnected():
            print("Reconnected! IP:", wlan.ifconfig()[0])
        else:
            print("Failed to reconnect.")


WEB_APP_URL = "https://script.google.com/macros/s/AKfycbzUddqzT00kEj8JDfpZjlaUT-aig-Pl9KcgjIIWMZ0PJmUQ0NQIKWapx7zgYb0uGUze/exec"

location = "bedroom" 

num_readings = 60

temperature_list = []
pressure_list = []

for i in range(num_readings):
    temp = sensor.temperature
    pres = sensor.pressure
    temperature_list.append(temp)
    pressure_list.append(temp)
    
    data = {
        "temperature": temp,
        "pressure": pres,
        "location": location
    }
    
    try:
        response = urequests.post(
            WEB_APP_URL,
            data=ujson.dumps(data),
            headers={"Content-Type": "application/json"}
        )
        
        print("Sent:", data, "Response:", response.text)
        response.close()

    except Exception as e:
        print("Error sending data:", e)
        
        connect_wifi()  
    
    time.sleep(5) 

max_temp = max(temperature_list)
min_temp = min(temperature_list)
avg_temp = sum(temperature_list)/len(temperature_list)

print("Max Temperature:", max_temp)
print("Min Temperature:", min_temp)
print("Average Temperature:", avg_temp)
