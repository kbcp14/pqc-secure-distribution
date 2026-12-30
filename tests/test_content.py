import sys; sys.path.insert(0, "../src")
from content_service import ContentService

def test_hash():
    svc = ContentService()
    h = svc.compute_hash(b"hello pqc")
    assert len(h) == 64, "SHA-256 hex should be 64 chars"
    print(f"✓ Hash test passed: {h[:16]}...")

if __name__ == "__main__":
    test_hash()
