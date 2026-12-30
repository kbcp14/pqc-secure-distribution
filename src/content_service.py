import hashlib, os

class ContentService:
    def __init__(self, upload_dir="uploads"):
        self.upload_dir = upload_dir
        os.makedirs(upload_dir, exist_ok=True)

    def save_file(self, filename: str, data: bytes) -> str:
        path = os.path.join(self.upload_dir, filename)
        with open(path, "wb") as f:
            f.write(data)
        return path

    def compute_hash(self, data: bytes) -> str:
        return hashlib.sha256(data).hexdigest()
