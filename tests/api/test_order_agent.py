from unittest.mock import patch

from app.agents.order_agent import run_order_agent

TOOL_PATH = "app.agents.order_agent.fetch_order_from_db"


def test_agent_bypasses_tool_for_general_queries():
    """Test the agent doesn't trigger tool for conversational prompts"""
    prompt = "Hi Gaia, Whats is 10+18?"

    with patch(TOOL_PATH) as mock_tool:
        response = run_order_agent(prompt)

        assert "28" in response
        mock_tool.assert_not_called()
        print("\n[SUCCESS] Agent correctly bypassed the database tool")


def test_agent_invokes_tool_for_order_queries():
    """Test the agent trigger tool for order related prompts"""
    prompt = "Hi Gaia, Where is my order 12345?"

    with patch(TOOL_PATH) as mock_tool:
        mock_tool.return_value = "Shipped - Arriving in 3 days."

        response = run_order_agent(prompt)

        mock_tool.assert_called_once()

        called_args = mock_tool.call_args[0][0]
        assert "12345" in str(called_args)

        assert "3 days" in response
        print("\n[SUCCESS] Agent correctly called the mocked database tool")
