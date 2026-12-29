import secrets
print(secrets.choice(range(10**5, 10**6)))
print(secrets.token_hex(8))
