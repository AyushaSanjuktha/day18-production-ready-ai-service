from types import SimpleNamespace
from unittest.mock import patch

from ai_project_skeleton.policy_rag import client, generate_with_retry


class RateLimitError(Exception):
    code = 429


responses = [
    RateLimitError("Rate limit exceeded"),
    RateLimitError("Rate limit exceeded"),
    SimpleNamespace(text="OK - Request successful")
]

with patch.object(
    client.models,
    "generate_content",
    side_effect=responses
):
    result = generate_with_retry("Test prompt")

print("\nFinal result:", result)
