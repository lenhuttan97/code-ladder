from costs import break_even_requests, monthly

INPUT, OUTPUT = 400, 20  # tokens of one classification request
for requests in (10_000, 1_000_000, 100_000_000):
    print(f"{requests:>11,} requests/month: API ${monthly(requests, INPUT, OUTPUT):,.2f}")
for server in (200, 1500):  # assumed monthly price of a rented GPU server, check your provider
    print(f"server ${server}/month breaks even at {break_even_requests(server, INPUT, OUTPUT) / 1e6:.0f} million requests")
