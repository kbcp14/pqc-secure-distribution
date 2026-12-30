# Architecture

## Signing Pipeline
1. SHA-256 Hash
2. Dilithium3 Sign (Bouncy Castle BCPQC)
3. Persist Metadata to H2 DB
4. Audit Log emission

## Security Measures
- Post-quantum safe signatures: Dilithium3
- Key encapsulation: Kyber-768
- Symmetric encryption: AES-256-GCM
- Session tokens: JWT HS512 (24hr)
