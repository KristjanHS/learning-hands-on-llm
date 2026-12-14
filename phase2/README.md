# Phase 2 — Local RAG Experimentation

Retrieval-Augmented Generation (RAG) on a local machine: FAISS and Weaviate proofs of concept first, then a PDF ingest and Q&A app on Ollama.

## Directory Layout

```text
phase2/
├── python_PoC_scripts/       # FAISS and Weaviate proofs of concept
├── RAG_app/                  # PDF ingest and Q&A loop
├── docker/                   # Weaviate compose file and model notes
├── batch_and_shell/          # Shell startup guide
├── Continue_AI_coder/        # Continue (VS Code) config
└── tests/                    # pytest tests
```

## Key Components

- `python_PoC_scripts/rag_FAISS.py`: embeds text with `nomic-embed-text-v1.5`, stores it in FAISS and runs a similarity search.
- `RAG_app/ingest_pdf.py`: splits PDFs into chunks and upserts them into a local Weaviate.
- `RAG_app/qa_loop.py`: answers questions in the console from the retrieved chunks, using an Ollama model.
