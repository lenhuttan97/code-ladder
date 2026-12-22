emails = [" Lan@Example.com", "minh@example.com ", "", "LAN@example.com"]

unique = {email.strip().lower() for email in emails if email.strip()}
print(sorted(unique))
