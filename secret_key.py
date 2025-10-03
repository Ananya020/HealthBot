import secrets
import base64

# Generate a 32-byte random key
secret_key = secrets.token_urlsafe(32)
print(f"Generated SECRET_KEY: {secret_key}")