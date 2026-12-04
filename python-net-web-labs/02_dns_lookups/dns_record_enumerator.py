import dns.resolver

domain = "google.com"

for record_type in ["A", "AAAA", "MX", "NS"]:
    print(f"\n{record_type} Records:")
    try:
        answers = dns.resolver.resolve(domain, record_type)
        for answer in answers:
            print(answer)
    except Exception as e:
        print("Unable to retrieve records:", e)
