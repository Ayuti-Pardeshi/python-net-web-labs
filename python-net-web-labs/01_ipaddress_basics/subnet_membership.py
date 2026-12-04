import ipaddress

ip = ipaddress.ip_address("192.168.1.25")
net = ipaddress.ip_network("192.168.1.0/24")

print(f"Is {ip} in {net}? ->", ip in net)
