# AI Engineer Roadmap (1 hour/day) — Project-first

_Last updated: 2026-03-09_

## Goal

Become an AI Engineer (backend-focused) capable of building real, production-style AI systems.

## Principles (how we learn)

- 1 hour/day: consistency > intensity
- Learn by shipping: each stage produces a working demo
- Keep architecture simple and modular (router → service → provider)
- Avoid advanced orchestration frameworks early (e.g., LangChain) unless explicitly requested
- Strong validation and clear API contracts (Pydantic)

## Tech stack (current)

- Python 3.11
- FastAPI
- Pydantic
- VS Code
- Windows
- Virtual environments (.venv)

## Portfolio project

**ai-assistant** — a FastAPI AI microservice.

---

## Stage 1 — LLM Foundations (FastAPI AI microservice)

**Objective:** Build a clean chat API and learn core LLM interaction patterns.

### API & architecture checklist

- [x] FastAPI app created and routers wired
- [x] `GET /health`
- [x] `POST /chat` endpoint
- [x] Pydantic request/response models for chat
- [x] Clean separation: router → service → provider
- [x] Fake AI provider (default) for local development
- [x] Optional OpenAI provider behind env config
- [x] Automated tests for `/chat`
- [x] `requirements.txt` created (minimal pins)
- [x] `.gitignore` added
- [x] Pushed to GitHub

### LLM feature checklist (next steps)

- [x] Add a centralized **system prompt** (single place to edit)
- [ ] Add **structured outputs** (LLM returns JSON validated by Pydantic)
- [ ] Add **streaming responses** (server streams tokens/chunks)
- [ ] Add **function calling / tool calling** (one tool end-to-end)
- [ ] Add request logging + correlation (keep `request_id` across layers)

### How to run (quick)

- Run API: `uvicorn main:app --reload`
- Run tests: `python -m unittest -q`
- Fake provider (default): no env vars needed
- OpenAI provider (later): set `AI_PROVIDER=openai` and `OPENAI_API_KEY=...`

---

## Stage 2 — RAG Systems

**Objective:** Answer from documents with retrieval (grounded responses).

- [ ] Embeddings + chunking strategy
- [ ] Vector store (start simple; pick production-appropriate later)
- [ ] Ingestion pipeline (index documents)
- [ ] Retrieval pipeline (retrieve → optionally rerank → generate)
- [ ] Evaluation (small labeled set + metrics)

---

## Stage 3 — Agents & AI Automation

**Objective:** Multi-step tool-using workflows with safety and observability.

- [ ] Tool schema design (inputs/outputs validated)
- [ ] Guardrails (allowed tools, timeouts, validation)
- [ ] Minimal state/memory strategy (what to persist, what not to)

---

## Stage 4 — Production AI Systems

**Objective:** Make the service robust, observable, and cost-aware.

- [ ] Caching
- [ ] Monitoring/metrics
- [ ] Cost controls (limits, model selection)
- [ ] Security hardening (secrets, rate limits, validation)
- [ ] Deployment (only after API is stable)

---

## Stage 5 — Model Fine-tuning

**Objective:** Fine-tune for a narrow task and optimize inference.

- [ ] HuggingFace basics
- [ ] LoRA / QLoRA
- [ ] Dataset creation + quality control
- [ ] Inference optimization (quantization, batching)

---

## Progress log

- 2026-03-08: Implemented `/health` and `/chat` (fake-first), added tests, requirements, `.gitignore`, and pushed to GitHub.
- 2026-03-09: Added a centralized system prompt (`AI_SYSTEM_PROMPT`) and verified it is sent as the first `system` message for the OpenAI provider.
