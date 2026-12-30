# pqc-secure-distribution
# PQC Secure Distribution

A Python-based secure content distribution prototype exploring
Post-Quantum Cryptography (PQC). The project focuses on authentication,
content integrity, verification, and audit logging.

## Project Overview

The system explores how secure content distribution can evolve to
address future quantum computing threats. Its modular architecture
provides a foundation for integrating post-quantum cryptographic
algorithms.

## Features

- User authentication using HMAC
- Secure content storage
- SHA-256 file hashing
- Content verification service
- Structured JSON audit logging
- Modular service architecture
- Docker Compose configuration

## Technologies Used

- Python
- SHA-256
- HMAC
- Docker Compose
- YAML
- JSON

## Architecture

| Service | Purpose | Configured Port |
|---------|---------|-----------------|
| API Gateway | Request routing | 8080 |
| Authentication | User authentication | 8081 |
| Content Service | File storage and hashing | 8082 |
| Verification | Signature verification prototype | 8083 |
| Logging | Audit event recording | 8084 |

## Post-Quantum Cryptography Roadmap

- ML-DSA (Dilithium) digital signatures
- ML-KEM (Kyber) key encapsulation
- AES-256-GCM authenticated encryption
- Cryptographic key management

## Project Structure

    pqc_project/
    ├── src/
    ├── api/
    ├── config/
    ├── scripts/
    ├── tests/
    ├── docs/
    └── README.md

## Getting Started

Clone the repository:

    git clone https://github.com/kbcp14/pqc-secure-distribution.git
    cd pqc-secure-distribution

Run the Python entry point from the project directory:

    python src/main.py

## Future Improvements

- Integrate production-ready PQC libraries
- Implement real digital signature verification
- Add encrypted file storage
- Improve API security and access control
- Add automated security tests

## Author

Pallavi C.  
Information Science Engineering, 4th Year  
RV College of Engineering

GitHub: https://github.com/kbcp14
