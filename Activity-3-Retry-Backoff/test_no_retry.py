from unittest.mock import patch

from ai_project_skeleton.policy_rag import client, generate_with_retry


class ClientError(Exception):
    def __init__(self, code):
        self.code = code
        super().__init__(f"Client error: {code}")


for status in [400, 401]:
    print(f"\nTesting error {status}")

    with patch.object(
        client.models,
        "generate_content",
        side_effect=ClientError(status)
    ) as mock_call:

        try:
            generate_with_retry("Test prompt")
        except ClientError as e:
            print("Error raised:", e)

        print("Number of attempts:", mock_call.call_count)
