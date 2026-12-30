# Verification Service - Dilithium3 Signing (stub)
class VerificationService:
    def sign(self, hash_hex: str) -> dict:
        # In production: uses Bouncy Castle BCPQC Dilithium3
        return {
            "hash": hash_hex,
            "signature": "DILITHIUM3_SIG_PLACEHOLDER",
            "public_key": "DILITHIUM3_PUBKEY_PLACEHOLDER"
        }

    def verify(self, hash_hex: str, signature: str, public_key: str) -> bool:
        return bool(signature and public_key and hash_hex)
