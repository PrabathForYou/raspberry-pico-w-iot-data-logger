import network
import urequests
import time
from machine import Pin, I2C
from bmp280 import BMP280

#ssid = "Spark"
#password = "11111111"

ssid = "Dialog 4G 930"
password = "7DF7BAd1"

# Connect to WiFi
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)
print("Connecting to WiFi...")
while not wlan.isconnected():
    time.sleep(1)
print("Connected! IP:", wlan.ifconfig()[0])

i2c = I2C(0, scl=Pin(1), sda=Pin(0))
sensor = BMP280(i2c, addr=0x76)


#Check if the sheet app deployments is still enabled before sending the request
WEB_APP_URL = "https://script.google.com/macros/s/AKfycbxiGOmltL2uo84KvXHK0m2ggBNtjZyi6EBOUt0HI5KGnAwo7etw79uiXIHhhPWBK8EH/exec"

for i in range(20):
    temperature = sensor.temperature
    pressure = sensor.pressure / 100  # hPa

    data = {"temperature": temperature, "pressure": pressure}
    
    try:
        response = urequests.post(WEB_APP_URL, json=data)
        print("Sent data:", data, "Response:", response.text)
        response.close()
    except Exception as e:
        print("Error sending data:", e)
    
    time.sleep(5)  # 5 sec delay between readings