import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import helpdesk_agent


def test_graceful_degradation():

    with patch.object(helpdesk_agent, "filter_input", return_value=True):
        with patch.object(
            helpdesk_agent,
            "generate_with_fallback",
            side_effect=Exception("Both models failed")
        ):
            with patch.object(
                helpdesk_agent,
                "get_local_policy_notes",
                return_value="Relevant local policy notes."
            ):
                with patch.object(helpdesk_agent, "log_event"):
                    result = helpdesk_agent.run_agent(
                        "password security access"
                    )

    assert "temporarily unavailable" in result.lower()
    assert "Relevant local policy notes." in result
