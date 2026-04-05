import network
import socket
import time
from machine import Pin, I2C
from bmp280 import BMP280
from utime import sleep

ssid = "Spark"
password = "11111111"

wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(ssid, password)

print("Connecting to WiFi...")

while not wlan.isconnected():
    time.sleep(1)

print("Connected!")
print("IP address:", wlan.ifconfig()[0])

i2c = I2C(0, scl=Pin(1), sda=Pin(0))
bmp = BMP280(i2c, addr=0x76)

addr = socket.getaddrinfo('0.0.0.0', 8080)[0][-1] 
server = socket.socket()
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind(addr)
server.listen(1)

print("Web server running on port 8080...")

while True:
    client, addr = server.accept()
    print("Client connected:", addr)

    temperature = bmp.temperature
    pressure = bmp.pressure

    html = f"""
    <html>
    <head>
    <title>Pico W Sensor</title>
    </head>
    <body>
    <h1>BMP280 Sensor Readings</h1>
    <p>Temperature: {temperature:.2f} C</p>
    <p>Pressure: {pressure:.2f} hPa</p>
    </body>
    </html>
    """

    request = client.recv(1024)
    client.send(b"HTTP/1.1 200 OK\r\nContent-Type: text/html\r\n\r\n")
    client.send(html.encode('utf-8'))
    client.close()