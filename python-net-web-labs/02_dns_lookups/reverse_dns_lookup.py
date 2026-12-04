import dns.resolver
import dns.reversename

ip = "8.8.8.8"
query = dns.reversename.from_address(ip)
answer = dns.resolver.resolve(query, "PTR")

print(f"Reverse DNS (PTR) for {ip}:")
for record in answer:
    print(record)
