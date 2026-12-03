import sys
import time
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient
import main

client = TestClient(main.app)

with patch.object(main, "answer", side_effect=lambda q: time.sleep(2)):
    with patch.object(main, "REQUEST_TIMEOUT_SECONDS", 0.1):
        response = client.post(
            "/ask",
            headers={"X-API-Key": "my-test-key-123"},
            json={"question": "Test timeout"}
        )

print("Status code:", response.status_code)
print("Response:", response.json())