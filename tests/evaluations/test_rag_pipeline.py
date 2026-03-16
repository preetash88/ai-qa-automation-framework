from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
import os
from datasets import Dataset
from ragas import evaluate
from ragas.metrics import faithfulness, answer_relevancy

from ragas.embeddings import GoogleEmbeddings


def mock_rag_output():
    return {
        "question": ["When was the company Gaia founded and who is the CEO?"],
        "answer": ["Gaia was founded in 2012 by GAIA-OAK."],
        "contexts": [
            ["Gaia Corp was officially incorporated in 2012. The current CEO is GAIA OAK, who took over in 2015."]],
        "ground_truth": ["It was founded in 2012. The CEO is Sarah Jenkins."]
    }


def test_rag_faithfulness_and_relevancy(mock_rag_output):
    gemini_llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        google_api_key=os.getenv("GEMINI_API_KEY"),
    )

    gemini_embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001",
        google_api_key=os.getenv("GEMINI_API_KEY")
    )

    dataset = Dataset.from_dict(mock_rag_output)

    faithfulness.llm = gemini_llm

    answer_relevancy.llm = gemini_llm
    answer_relevancy.embeddings = gemini_embeddings

    print("\n[RAGAS] Evaluating pipeline. (Expecting a 429 Quota Error here!)...")

    result = evaluate(
        dataset=dataset,
        metrics=[faithfulness, answer_relevancy],
    )

    print(f"\n[RAGAS SCORES]: {result}")

    assert result["faithfulness"] >= 0.80
    assert result["answer_relevancy"] >= 0.80
