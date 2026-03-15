from abc import ABC

from deepeval.models import DeepEvalBaseLLM
from langchain_google_genai import ChatGoogleGenerativeAI
from langfuse.langchain import CallbackHandler
from tenacity import retry, stop_after_attempt, wait_exponential


class GeminiJudge(DeepEvalBaseLLM):
    """Custom wrapper to use Gemini as the evaluating judge in DeepEval"""

    def __init__(self, model_name="gemini-2.5-flash-lite", *args, **kwargs):
        # super().__init__(*args, **kwargs)
        self.model = ChatGoogleGenerativeAI(model=model_name)

    def load_model(self):
        return self.model

    def _clean_response(self, text: str) -> str:
        return text.strip().removeprefix("```json").removesuffix("```").strip()

    def generate(self, prompt: str) -> str:
        langfuse_handler = CallbackHandler()
        res = self.model.invoke(prompt, config={"callbacks": [langfuse_handler]})
        return self._clean_response(res.content)

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
    async def a_generate(self, prompt: str) -> str:
        langfuse_handler = CallbackHandler()

        # Pass the handler to ainvoke
        res = await self.model.ainvoke(
            prompt,
            config={"callbacks": [langfuse_handler]}
        )
        return self._clean_response(res.content)

    def get_model_name(self) -> str:
        return "gemini-2.5-pro"
