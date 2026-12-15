import secrets

SECRET_KEY = secrets.token_urlsafe(32)  # Generate a random secret key

print(f"Generated SECRET_KEY: {SECRET_KEY}")
