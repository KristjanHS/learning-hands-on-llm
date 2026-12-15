# learning-hands-on-llm

Notebooks and scripts from learning to run LLMs on a local GPU, kept as a replayable record of what worked.
The phase 2 RAG app grew into its own project, [kri-local-rag](https://github.com/KristjanHS/kri-local-rag).

[![Lint and Test](https://github.com/KristjanHS/learning-hands-on-llm/actions/workflows/python-lint-test.yml/badge.svg)](https://github.com/KristjanHS/learning-hands-on-llm/actions/workflows/python-lint-test.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

## Quick start

You need Python 3.12 and [uv](https://docs.astral.sh/uv/). An NVIDIA GPU is optional; `pyproject.toml` pins torch to `2.7.1+cu128`.

It was built and run on Ubuntu under WSL 2, and CI runs on Ubuntu. The torch pin has Linux and Windows wheels but none for macOS, so `uv sync` fails on a Mac. Native Windows is not tested, and the shell scripts need bash.

```bash
git clone https://github.com/KristjanHS/learning-hands-on-llm
cd learning-hands-on-llm
uv sync --python 3.12 --extra phase2
uv run jupyter lab phase0/notebooks/test_jupyter_WSL_GPU.ipynb
```

The phase extras are cumulative, so `--extra phase2` also installs what phase 0 and phase 1 need.

## What it does

| Phase | Covers |
|---|---|
| [phase0](phase0/readme.md) | WSL 2 with CUDA and a PyTorch GPU wheel, first notebooks on the local GPU |
| [phase1](phase1/README.md) | Ollama and Oobabooga run locally, throughput benchmarks, Colab tunnels, AI coding assistants in VS Code |
| [phase2](phase2/README.md) | Local RAG: FAISS and Weaviate proofs of concept, then a PDF ingest and Q&A app on Ollama |

Notebooks are in `phase0/notebooks/` and `phase1/colab_notebooks/`. The phase 2 scripts are in `phase2/python_PoC_scripts/` and `phase2/RAG_app/`.

`skills/` has two Claude Code skills. `install-skill` installs a skill from a GitHub URL; `llm-security-auditor` checks a skill or plugin for prompt-injection threats.

## How it works

Each phase is its own folder with a README, a `requirements.txt` and a `tests/` folder.
One root `pyproject.toml` holds a dependency extra per phase and pulls torch from the PyTorch CUDA 12.8 index.

## How it was built

I wrote the phase 0 and phase 1 READMEs from my shell history, so each command block can be replayed on a fresh WSL Ubuntu install. Committing early, even messy work, kept that learning path.
From phase 1 on I coded with AI assistants, and their configs stay tracked: Gemini CLI ([setup guide](phase1/Gemini_CLI_setup.md), `.gemini/`), Continue (`phase2/Continue_AI_coder/`) and Claude Code (`.claude/`).
The later cleanup (Ruff in place of black and flake8, pyright fixes) followed written plans in [docs/plans/old_already_implemented/](docs/plans/old_already_implemented/). The Claude Code setup is published as [claudeconf](https://github.com/KristjanHS/claudeconf).

## Tests

```bash
uv run pytest --tb=short
```

CI (`.github/workflows/python-lint-test.yml`) runs `ruff check`, `ruff format --check` and pytest on every push and pull request to main.

## Limitations

- This is a learning log, not a product: `pyproject.toml` installs no package, and phase 0 is exploratory and rough on purpose.
- The phase READMEs record the setup as it was then. Their version numbers (Python 3.11, PyTorch 2.5.1 + cu121) do not all match the root `pyproject.toml`.
- The torch pin is a CUDA 12.8 wheel, and the PyTorch tuning notes in phase 1 are for an RTX 3070 ([torch_optimized_on_RTX3070.md](phase1/torch_optimized_on_RTX3070.md)).
- Use Python 3.12, the version CI runs: torch 2.7.1 has no wheel for 3.14.

## License

MIT. See [LICENSE](LICENSE).
