# Model Card for Production GenAI Demo

## Model Details
- Base Model: (e.g. GPT-4 via OpenAI API)
- Orchestration: LangChain + FastAPI
- Retrieval: Pinecone/Weaviate + LlamaIndex

## Intended Use
- Educational demo of production-grade GenAI pipeline
- Not for medical, legal, or financial advice

## Limitations
- Knowledge cutoff of base model
- Susceptible to hallucination if retriever returns poor context

## Ethical Considerations
- Data provenance: user-provided or synthetic test docs
- Guardrails: prompt evals + refusal patterns

## Evaluation
- Promptfoo regression tests
- Human spot checks
- Latency and cost tracked
