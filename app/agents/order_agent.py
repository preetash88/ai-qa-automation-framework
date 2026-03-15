import os

from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent

load_dotenv()


def fetch_order_from_db(order_id: str) -> str:
    """Simulates database lookup"""
    print(f"\n[DB EXECUTION] Checking database for order: {order_id}...")
    db_mock = {
        "12345": "Shipped - Arriving in 3days",
        "99999": "Processing - delay in warehouse"
    }
    return db_mock.get(order_id, "Order id not found in database.")


# 1. Define the Tool (The Agent's connection to the "outside world")
@tool
def check_order_status(order_id: str) -> str:
    """Use this tool to check the status of an order"""
    return fetch_order_from_db(order_id)


# 2. Build the agent state machine
def run_order_agent(prompt: str) -> str:
    """Initializes the LLM, binds the tool and runs the Langgraph agent"""

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash-lite",
        google_api_key=os.getenv("GEMINI_API_KEY"),
    )

    tools = [check_order_status]
    agent_executor = create_agent(llm, tools)

    response = agent_executor.invoke({"messages": ["user", prompt]})

    return response["messages"][-1].content
