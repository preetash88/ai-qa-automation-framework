import os

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from langfuse import observe
from langfuse.langchain import CallbackHandler
from tenacity import retry, stop_after_attempt, wait_exponential

load_dotenv()

@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
@observe
async def get_gemini_response(prompt: str) -> str:
    """Simple async wrapper around gemini 2.5 flash lite"""

    langfuse_handler = CallbackHandler()

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-pro",
        google_api_key=os.getenv("GEMINI_API_KEY"),
    )

    response = await llm.ainvoke(
        [HumanMessage(content=prompt)],
        config={"callbacks": [langfuse_handler]}
    )
    return response.content
