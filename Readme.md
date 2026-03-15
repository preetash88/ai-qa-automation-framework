# 🚀 Enterprise AI QA Automation Framework

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![Playwright](https://img.shields.io/badge/Playwright-UI_Testing-2EAD33.svg)
![Pytest](https://img.shields.io/badge/Pytest-Asyncio-yellow.svg)
![Docker](https://img.shields.io/badge/Docker-CI%2FCD-2496ED.svg)

A state-of-the-art, end-to-end testing architecture designed to evaluate, observe, and validate Large Language Models (LLMs) and Multi-Agent AI systems. 

This framework moves beyond traditional UI testing by implementing **LLM-as-a-Judge evaluations**, **autonomous agent state-transition testing**, and **network interception**, completely containerized for modern CI/CD pipelines.

## ✨ Key Features

* 🧠 **Multi-Agent State Testing (LangGraph):** Spies on and validates autonomous AI agents to ensure proper reasoning and tool-calling (mocking internal databases to prevent load).
* ⚖️ **LLM-as-a-Judge (DeepEval):** Replaces hardcoded string assertions with AI-driven grading metrics (e.g., Answer Relevancy) utilizing a custom Gemini wrapper with exponential backoff for rate limiting.
* 🔭 **AI Observability (Langfuse):** Full tracing of token usage, API latency, and hidden DeepEval grading prompts for completely transparent testing.
* 🎭 **Frontend UI Mocking (Playwright):** Intercepts outbound network requests from the UI layer to the AI backend, mocking responses to enable zero-cost, flake-free frontend testing.
* 🐳 **Containerized CI/CD (Docker & GitHub Actions):** Fully portable environment containing Playwright browser binaries and async execution rules, ready to run on any cloud runner.

## 🛠️ Tech Stack

* **Core Testing:** `pytest`, `pytest-asyncio`, `playwright`
* **AI Backend:** `langchain`, `langgraph`, Google Gemini 2.5 Pro/Flash
* **Evaluation & Telemetry:** `deepeval`, `langfuse`
* **Infrastructure:** Docker, GitHub Actions, Tailwind CSS (SUT)

## 📂 Architecture Overview

```text
ai-qa-framework/
├── .github/workflows/      # CI/CD pipeline configuration
├── app/                    # The System Under Test (SUT)
│   ├── agents/             # LangGraph state machines & tools
│   ├── chat.html           # Production-grade Tailwind Chat UI
│   └── dummy_llm.py        # Standard LangChain LLM wrappers
├── core/                   # Framework utilities
│   └── gemini_judge.py     # Custom LLM-as-a-Judge wrapper
├── tests/                  # Test Suites
│   ├── api/                # Agent state transition & tool validation tests
│   ├── evaluations/        # DeepEval metric grading scripts
│   └── ui/                 # Playwright E2E & network mocking tests
├── Dockerfile              # Playwright-optimized container image
└── requirements.txt        # Strict dependency tracking

🚀 Getting Started (Local Development)
1. Prerequisites
Python 3.11+

A Google Gemini Developer API Key

Langfuse API Keys (Public, Secret, and Host)

2. Installation
git clone [https://github.com/YourUsername/ai-qa-automation-framework.git](https://github.com/YourUsername/ai-qa-automation-framework.git)
cd ai-qa-automation-framework
pip install -r requirements.txt
playwright install

3. Environment Variables
Create a .env file in the project root:

Plaintext
GOOGLE_API_KEY=your_google_api_key
LANGFUSE_PUBLIC_KEY=your_langfuse_public_key
LANGFUSE_SECRET_KEY=your_langfuse_secret_key
LANGFUSE_HOST=[https://cloud.langfuse.com](https://cloud.langfuse.com)
4. Running the Tests
Run Agent/Tool Validation Tests: pytest tests/api/ -v

Run Playwright UI Network Mocks: pytest tests/ui/ -v

Run DeepEval LLM-as-a-Judge (Requires API Quota): deepeval test run tests/evaluations/

🐳 Running via Docker
To execute the entire suite within an isolated, CI/CD-ready container:

Bash
# Build the image
docker build -t ai-qa-framework .

# Run the container (injecting secrets dynamically)
docker run --rm \
  -e GOOGLE_API_KEY="your_api_key" \
  -e LANGFUSE_PUBLIC_KEY="your_public_key" \
  -e LANGFUSE_SECRET_KEY="your_secret_key" \
  -e LANGFUSE_HOST="[https://cloud.langfuse.com](https://cloud.langfuse.com)" \
  ai-qa-framework pytest tests/ -v

*(Note: Don't forget to swap out `YourUsername` in the clone URL with your actual GitHub username!)*

### 🚀 Your Next Steps:

1. Create and save that `README.md` file.
2. Run `git add .` again (to capture the new README).
3. Run `git commit -m "feat: complete AI QA framework with LangGraph, DeepEval, Playwright, and README"`
4. Follow those GitHub setup steps to push it to the cloud.

Let me know once it is up on GitHub! We can then wire up the GitHub Secrets so your pipeline runs successfully.