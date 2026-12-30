import hashlib, hmac, base64

class AuthService:
    def __init__(self, secret: str):
        self.secret = secret.encode()

    def generate_token(self, user: str, role: str) -> str:
        payload = f"{user}:{role}"
        sig = hmac.new(self.secret, payload.encode(), hashlib.sha512).digest()
        return base64.b64encode(sig).decode()

    def verify_token(self, token: str, user: str, role: str) -> bool:
        expected = self.generate_token(user, role)
        return hmac.compare_digest(token, expected)
