# API Reference

## POST /api/content/upload
Upload and sign a software package.
- Auth: Bearer token (ADMIN only)
- Body: multipart/form-data (file, folder, version)
- Response: { file_id, hash, signature, public_key }

## GET /api/verify/{id}
Verify a package's Dilithium3 signature.
- Response: { valid: true/false, timestamp }

## GET /api/audit/logs
Fetch structured audit logs.
- Response: [ { timestamp, event, data } ]
