import ipaddress

ip = ipaddress.ip_address("10.2.3.1")

print("IP address:", ip)
print("Version:", ip.version)
print("Private:", ip.is_private)
print("Loopback:", ip.is_loopback)
