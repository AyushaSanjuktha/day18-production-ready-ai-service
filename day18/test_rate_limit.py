import os
import uuid
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from fastapi.testclient import TestClient
import main


def test_rate_limit():

    api_key = "test-" + str(uuid.uuid4())

    client = TestClient(main.app)

    with patch.dict(os.environ, {"API_ACCESS_KEY": api_key}):
        with patch.object(main, "answer", return_value="Test answer"):

            responses = []

            for i in range(11):
                response = client.post(
                    "/ask",
                    headers={"X-API-Key": api_key},
                    json={"question": "Test question"}
                )

                responses.append(response.status_code)

    assert responses[:10] == [200] * 10
    assert responses[10] == 429

    assert response.headers.get("Retry-After") == "60"
