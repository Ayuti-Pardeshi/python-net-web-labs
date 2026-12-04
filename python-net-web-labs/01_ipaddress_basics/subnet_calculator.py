import ipaddress

net = ipaddress.ip_network("192.168.1.0/26")

print("Network:", net.network_address)
print("Broadcast:", net.broadcast_address)
print("Netmask:", net.netmask)
print("Number of addresses:", net.num_addresses)
