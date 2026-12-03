from types import SimpleNamespace
from unittest.mock import patch

from ai_project_skeleton.policy_rag import client, generate_with_retry


class RateLimitError(Exception):
    code = 429


def test_retry_after_rate_limit():

    responses = [
        RateLimitError("Rate limit exceeded"),
        RateLimitError("Rate limit exceeded"),
        SimpleNamespace(text="OK - Request successful")
    ]

    with patch.object(
        client.models,
        "generate_content",
        side_effect=responses
    ) as mock_generate:

        with patch("ai_project_skeleton.policy_rag.time.sleep"):
            result = generate_with_retry("Test prompt")

    assert result == "OK - Request successful"
    assert mock_generate.call_count == 3
