import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

with patch.object(main, "answer", return_value="Test answer"):
    for i in range(11):
        response = client.post(
            "/ask",
            headers={"X-API-Key": "my-test-key-123"},
            json={"question": "Test question"}
        )

        print(f"Request {i + 1}: {response.status_code}")

        if response.status_code == 429:
            print("Retry-After:", response.headers.get("Retry-After"))