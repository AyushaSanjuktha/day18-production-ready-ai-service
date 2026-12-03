import os
import sys
import time
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient
import main


def test_api_timeout():

    client = TestClient(main.app)
    api_key = "timeout-test-key"

    with patch.dict(os.environ, {"API_ACCESS_KEY": api_key}):
        with patch.object(main, "answer", side_effect=lambda q: time.sleep(2)):
            with patch.object(main, "REQUEST_TIMEOUT_SECONDS", 0.1):

                response = client.post(
                    "/ask",
                    headers={"X-API-Key": api_key},
                    json={"question": "Test timeout"}
                )

    assert response.status_code == 504
    assert response.json()["detail"] == "Request timed out. Please try again."
