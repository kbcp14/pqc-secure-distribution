# API Route definitions
ROUTES = {
    "POST /api/content/upload": "ContentService.upload",
    "GET  /api/content/{id}":   "ContentService.fetch",
    "POST /api/auth/login":     "AuthService.login",
    "GET  /api/audit/logs":     "LoggingService.list",
    "GET  /api/verify/{id}":    "VerificationService.check",
}
