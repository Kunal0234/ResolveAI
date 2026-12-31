# ResolveAI

**AI-powered customer support ticket resolver** — classifies tickets, retrieves grounded context from help docs, drafts a response, and knows when _not_ to answer.

## Why this project

Most fresher GenAI projects stop at "LLM classifies a ticket" or "RAG answers a question." TicketSense adds the piece that's missing from almost all of them: a **confidence/escalation check**. If retrieval similarity or classification confidence is low, the system flags the ticket as "needs human review" instead of generating a response it can't actually ground — because a wrong auto-reply to a customer is worse than no reply at all. That's the core design decision this project is built around.

## What it does

1. Takes a support ticket (plain text) as input
2. Classifies it — category + urgency — via an LLM, returned as validated structured JSON
3. Retrieves relevant help-doc snippets using sentence embeddings + a vector DB (RAG)
4. Generates a draft response grounded in retrieved docs, citing which doc it used
5. **Escalation check**: flags "needs human" when retrieval similarity or classification confidence falls below a threshold, instead of auto-answering
6. Persists tickets, classifications, and responses to a database
7. Ships a Streamlit UI, plus an evaluation script against a hand-labeled test set measuring classification accuracy and response groundedness

## Tech stack

| Component     | Choice                            | Why                                                                                      |
| ------------- | --------------------------------- | ---------------------------------------------------------------------------------------- |
| LLM           | Groq / Gemini (provider-agnostic) | Free tier; swappable if one hits rate limits mid-run                                     |
| Embeddings    | `sentence-transformers`           | Local, free, no API calls for retrieval                                                  |
| Vector DB     | Chroma                            | File-persisted, zero infra                                                               |
| Storage       | SQLite                            | Simple, no server needed for this scale                                                  |
| Frontend      | Streamlit                         | Fast to build, standard for GenAI demos                                                  |
| Orchestration | Raw API calls, no LangChain       | Built directly to understand RAG/classification internals rather than abstract them away |

## Design decisions

- **No LangChain (yet)** — classification, retrieval, and generation are hand-written so the mechanics (embedding, similarity search, prompt construction) aren't hidden behind a framework. Revisiting with LangChain is a possible post-MVP step.
- **Provider-agnostic LLM calls** — `call_llm(prompt, provider=...)` wraps Groq and Gemini behind one interface, with retry/backoff on rate limits, so the pipeline survives free-tier limits during long eval runs.
- **Local response caching during development** — prompt→response pairs are cached to disk while iterating, so repeated test runs don't burn API quota.

## Current progress

- [x] Project environment setup
- [x] Structured output schema for ticket classification (category, urgency, summary)
- [ ] Retry logic wired into live API calls
- [ ] Gemini provider added (provider-agnostic wrapper)
- [ ] Local response caching
- [ ] Retrieval (embeddings + Chroma)
- [ ] Grounded response generation with citations
- [ ] Escalation/confidence logic
- [ ] SQLite persistence
- [ ] Evaluation script + hand-labeled test set
- [ ] Streamlit UI

## Setup

```bash
git clone <repo-url>
cd ticketsense
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env  # add your GROQ_API_KEY and GEMINI_API_KEY
```

## Status

Actively under development. 
