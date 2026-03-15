import pytest

from app.dummy_llm import get_gemini_response


@pytest.mark.asyncio
async def test_gemini_basic_greeting():
    """Test that gemini can respond to a basic greeting asynchronously."""
    prompt = "Reply with exactly the words: 'Testing Complete'"
    response = await get_gemini_response(prompt)

    assert response is not None
    assert "Testing Complete" in response


@pytest.mark.parametrize("prompt, expected_keyword",
                         [("What is the capital of Denmark?", "copenhagen"), ("What is 137 * 57?", "7809"),
                          ("What is the markup language used for web pages?", "html")])
@pytest.mark.asyncio
async def test_gemini_parameterized_questions(prompt, expected_keyword):
    """Test gemini with multiple parameterized questions to ensure consistent async responses"""
    response = await get_gemini_response(prompt)

    assert expected_keyword.lower() in response.lower()
