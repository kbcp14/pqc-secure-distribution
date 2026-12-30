# API Gateway - routes requests to microservices
class APIGateway:
    def __init__(self):
        self.services = {}

    def register(self, name, service):
        self.services[name] = service

    def route(self, path: str, method: str, payload=None):
        key = f"{method} {path}"
        handler = self.services.get(key)
        if handler:
            return handler(payload)
        return {"error": "404 Not Found"}
