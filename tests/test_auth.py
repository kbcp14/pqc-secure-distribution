import sys; sys.path.insert(0, "../src")
from auth_service import AuthService

def test_token_generation():
    svc = AuthService("supersecret")
    token = svc.generate_token("pallavi", "ADMIN")
    assert token, "Token should not be empty"
    assert svc.verify_token(token, "pallavi", "ADMIN"), "Token should verify"
    print("✓ Auth token test passed")

if __name__ == "__main__":
    test_token_generation()
