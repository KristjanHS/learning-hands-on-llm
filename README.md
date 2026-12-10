# learning-hands-on-llm

Notebooks and scripts from learning to run LLMs on a local GPU, kept as a replayable record of what worked.

[![Lint and Test](https://github.com/KristjanHS/learning-hands-on-llm/actions/workflows/python-lint-test.yml/badge.svg)](https://github.com/KristjanHS/learning-hands-on-llm/actions/workflows/python-lint-test.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## What is in the repo

| Phase | Covers |
|---|---|
| [phase0](phase0/readme.md) | WSL 2 with CUDA and a PyTorch GPU wheel, first notebooks on the local GPU |
| [phase1](phase1/README.md) | Ollama and Oobabooga run locally, throughput benchmarks, Colab tunnels, AI coding assistants in VS Code |
| [phase2](phase2/README.md) | Local RAG: FAISS and Weaviate proofs of concept, then a PDF ingest and Q&A app on Ollama |

Notebooks are in `phase0/notebooks/`, `phase1/jupyter_notebooks/` and `phase1/colab_notebooks/`; each phase README lists its scripts.

`skills/` has two Claude Code skills. `install-skill` installs a skill from a GitHub URL; `llm-security-auditor` checks a skill or plugin for prompt-injection threats. The Claude Code setup behind them is at https://github.com/KristjanHS/claudeconf.

## Run one notebook

You need Python 3.12 and [uv](https://docs.astral.sh/uv/). An NVIDIA GPU is optional; `pyproject.toml` pins torch to `2.7.1+cu128`.

```bash
git clone https://github.com/KristjanHS/learning-hands-on-llm
cd learning-hands-on-llm
uv sync --python 3.12 --extra phase2
uv run jupyter lab phase0/notebooks/test_jupyter_WSL_GPU.ipynb
```

The phase extras are cumulative, so `--extra phase2` also installs what phase 0 and phase 1 need.

## What I learned

- Committing early, even messy work, preserves the learning path ([phase0](phase0/readme.md)).
- Phase 2's RAG app grew into its own project: https://github.com/KristjanHS/kri-local-rag.

## Limitations

- Phase 0 is exploratory and rough, and deliberately not organized into "final" code.
- The torch pin is a CUDA 12.8 wheel, and the PyTorch tuning notes in phase 1 are for an RTX 3070.
- Python 3.12 only: torch 2.7.1 has no wheel for 3.14.

## Tests

```bash
uv run pytest --tb=short
```

CI (`python-lint-test.yml`) runs `ruff check`, `ruff format --check` and pytest on every push and pull request to main.

## License

[MIT](LICENSE)
