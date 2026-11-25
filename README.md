# learning-hands-on-llm

Notebooks and scripts from learning to run LLMs on a local GPU.

[![Lint and Test](https://github.com/KristjanHS/learning-hands-on-llm/actions/workflows/python-lint-test.yml/badge.svg)](https://github.com/KristjanHS/learning-hands-on-llm/actions/workflows/python-lint-test.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

Phase 2's RAG app grew into https://github.com/KristjanHS/kri-local-rag.

## Quick start

You need Python 3.12 and [uv](https://docs.astral.sh/uv/). An NVIDIA GPU is optional; `pyproject.toml` pins torch to `2.7.1+cu128`.

```bash
git clone https://github.com/KristjanHS/learning-hands-on-llm
cd learning-hands-on-llm
uv sync --python 3.12 --extra phase2
uv run jupyter lab
```

## What it does

| Phase | Covers |
|---|---|
| [phase0](phase0/readme.md) | WSL 2 with CUDA and a PyTorch GPU wheel, first notebooks on the local GPU |
| [phase1](phase1/README.md) | Ollama and Oobabooga run locally, throughput benchmarks, Colab tunnels, AI coding assistants in VS Code |
| [phase2](phase2/README.md) | Local RAG: FAISS and Weaviate proofs of concept, then a PDF ingest and Q&A app on Ollama |

`skills/` has two Claude Code skills. `install-skill` installs a skill from a GitHub URL; `llm-security-auditor` checks a skill or plugin for prompt-injection threats. The Claude Code setup behind them is at https://github.com/KristjanHS/claudeconf.

## Tests

```bash
uv run pytest --tb=short
```

CI (`python-lint-test.yml`) runs `ruff check`, `ruff format --check` and pytest on every push and pull request to main.

## License

[MIT](LICENSE)
