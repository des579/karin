import network
import machine

print("this code is running in the raspberry pi")

print("creating wlan object")
wlan: network.WLAN = network.WLAN(network.STA_IF)
wlan.active(True)
print(wlan.scan())

print("testing")