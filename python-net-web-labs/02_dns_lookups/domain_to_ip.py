import dns.resolver

domain = "google.com"
answers = dns.resolver.resolve(domain, "A")

print(f"IPv4 (A) records for {domain}:")
for answer in answers:
    print(answer)
