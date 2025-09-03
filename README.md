# Production-Grade GenAI Demo

This repo demonstrates how to move from **data science prototyping** to **AI engineering for production**. 
It implements a retrieval-augmented generation (RAG) pipeline with agentic capabilities, tests, CI/CD, and governance artifacts.

## Features
- Retrieval-Augmented Generation (RAG) using LlamaIndex / Haystack
- Vector store integration (Pinecone or Weaviate)
- API service with FastAPI
- Prompt versioning & testing with promptfoo
- CI/CD via GitHub Actions
- Observability & evaluation hooks (LangSmith, traces)
- Model Card (docs/model_card.md)

## Getting Started
```bash
# clone the repo
git clone https://github.com/<your-org>/prod-genai-demo.git
cd prod-genai-demo/demo/api

# create virtualenv
python -m venv .venv
source .venv/bin/activate

# install dependencies
pip install -r requirements.txt

# run service
uvicorn main:app --reload
```

## Tests
```bash
pytest demo/tests
```

## CI/CD
- Linting, unit tests, and prompt evals run via GitHub Actions (`.github/workflows/ci.yml`).
