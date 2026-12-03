from unittest.mock import patch

import pytest

from ai_project_skeleton.policy_rag import client, generate_with_retry


class ClientError(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(f"Client error: {code}")


@pytest.mark.parametrize("status", [400, 401])
def test_no_retry_for_client_errors(status):

    with patch.object(
        client.models,
        "generate_content",
        side_effect=ClientError(status)
    ) as mock_call:

        with pytest.raises(ClientError):
            generate_with_retry("Test prompt")

    assert mock_call.call_count == 1
