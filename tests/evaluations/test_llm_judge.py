import pytest
from deepeval import assert_test
from deepeval.metrics import AnswerRelevancyMetric
from deepeval.test_case import LLMTestCase

from app.dummy_llm import get_gemini_response
from core.gemini_judge import GeminiJudge


@pytest.mark.asyncio
async def test_llm_answer_relevancy():
    """Test that  the SUT provides a highly relevant answer to the prompt"""
    prompt = "Explain quantum computing in one single sentence"

    actual_response = await get_gemini_response(prompt)
    print(f"\n[SUT Output]: {actual_response}")

    test_case = LLMTestCase(
        input=prompt,
        actual_output=actual_response,
    )

    judge = GeminiJudge()

    relevancy_metric = AnswerRelevancyMetric(
        threshold=0.7,
        model=judge,
        include_reason=True
    )

    assert_test(test_case, [relevancy_metric])
