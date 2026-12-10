# Cleanup & Pyright Zero-Error Plan

**Status:** ✅ SHIPPED 2026-12-10 — live Ollama check (Stage 2.5) owed
**Goal:** `pyright` 14 errors → 0 (8 own-code files), plus the draft's open cleanups.
**Baseline (2026-12-10):** pyright 1.1.409 = 14 errors; `ruff check` clean; `pytest` 24 passed.

All commands run from the repo root. One stage = one commit. D1–D4 were ruled 2026-12-10 (`## Rulings`); no stage is gated.

## Stage 1 — config and cosmetics

### Stage 1.1 — ruff pre-commit hook id
- Files: `.pre-commit-config.yaml`
- Change: `- id: ruff` → `- id: ruff-check`; keep `args: [--fix]`.
- Verify: `uv run pre-commit run ruff-check --all-files`

### Stage 1.2 — inert shebang
- Files: `phase1/python_code/continue_tutorial.py`
- Change: line 1 `""  #!/usr/bin/env python3` → `#!/usr/bin/env python3`; keep the `__future__` import and ASCII-art string.
- Verify: `head -1 phase1/python_code/continue_tutorial.py | grep -qx '#!/usr/bin/env python3' && uv run python -m py_compile phase1/python_code/continue_tutorial.py`

### Stage 1.3 — declare `httpx`
- Files: `pyproject.toml`, `uv.lock`
- Change: add `"httpx"` to the `phase2` extra (imported by `phase2/RAG_app/qa_loop.py:11`, only transitive today); run `uv lock`.
- Verify: `grep -q '^    "httpx",' pyproject.toml && uv lock --check`

## Stage 2 — pyright errors

### Stage 2.1 — `any` → `Any` (1 error)
- Files: `phase1/python_code/benchm_ollama_ChatOllama.py`
- Change: line 72 `response: any` → `response: Any`; add `from typing import Any`.
- Verify: `uv run pyright phase1/python_code/benchm_ollama_ChatOllama.py`

### Stage 2.2 — request payload type (1 error)
- Files: `phase2/RAG_app/qa_loop.py`
- Change: line 170 `payload: dict[str, object]` → `dict[str, Any]` (`Any` already imported).
- Verify: `uv run pyright phase2/RAG_app/qa_loop.py`

### Stage 2.3 — LLaVA script error handling (2 errors)
- Files: `phase1/python_code/LLava_image-use_colab_ollama.py`
- Change: `from ollama import Client, ResponseError`; `except ResponseError as e:`; after the print add `raise SystemExit(1)`.
- Verify: `uv run pyright phase1/python_code/LLava_image-use_colab_ollama.py`

### Stage 2.4 — torch stub false positives (4 errors) — D2 ruled
- Files: `phase0/python_scripts/torch_cuda_info.py:10`, `phase1/python_code/check_torch_threads.py:15`, `phase1/python_code/show_torch_nr_of_threads.py:19,22`
- Change: per-line `# pyright: ignore[<rule>]` naming the reported rule on each of these four lines (`torch.version.cuda`, `get_num_threads`, `set_num_threads`). No pyright config file.
- Verify: `uv run pyright phase0/python_scripts/torch_cuda_info.py phase1/python_code/check_torch_threads.py phase1/python_code/show_torch_nr_of_threads.py`

### Stage 2.5 — `ChatOllama` helper calls (6 errors) — D1 ruled
- Files: `phase1/python_code/helper_functions.py`, `phase1/python_code/local_llm/chat_helpers.py`
- Change: remove the `system=` / `streaming=` kwargs from both `ChatOllama(...)` calls (ignored at runtime: `extra="ignore"`). Wire `system_prompt` in for real: both helpers send it as a leading `SystemMessage` ahead of the user message. Dropping `streaming=` changes nothing at runtime; leave each function's own `stream` handling as it is.
- Behaviour change (intended): model output now follows the system prompt, so benchmark output differs from before.
- Live check: with Ollama reachable, call each helper once with a distinctive system prompt (e.g. "Reply only with the word PONG") and confirm the reply obeys it; record the output in the commit message. Ollama unreachable → commit on the pyright gate and list the live check as owed in the Stage 4 report.
- Change: `helper_functions.get_llm_response` return type → `str | AIMessage`; `chat_helpers.py:66` → `str(message.content).strip()`.
- Verify: `uv run pyright phase1/python_code/helper_functions.py phase1/python_code/local_llm/chat_helpers.py phase1/python_code/benchm_ollama_ChatOllama.py`

## Stage 3 — package imports

### Stage 3.1 — relative imports in `phase2/RAG_app` — D3 ruled: do it
- Files: `phase2/RAG_app/{delete_collection,ingest_pdf,qa_loop,retriever}.py`
- Change: `from config import` → `from .config import` (4 files); `qa_loop.py:14` `from retriever import` → `from .retriever import`.
- Change: `ingest_pdf.py:6` usage line → `python -m phase2.RAG_app.ingest_pdf --data-dir ./data`.
- Verify: `! grep -nE '^from (config|retriever) import' phase2/RAG_app/*.py && uv run pyright phase2/RAG_app && uv run pytest phase2/tests`
- Do not verify by importing the modules: `delete_collection` / `retriever` may reach a live Weaviate at import.

## Stage 4 — full verify

### Stage 4.1 — all gates
- Files: this plan (`git mv` to `docs/plans/old_already_implemented/` once green).
- Verify: `uv run pyright && uv run ruff check --no-cache . && uv run pytest`
- Expect: `0 errors`, `All checks passed!`, `24 passed`.

## Rulings (2026-12-10, user)

- **D1** Wire the prompt in as a `SystemMessage` (not the delete-only default). Benchmark output changes; live Ollama check per Stage 2.5.
- **D2** Per-line `# pyright: ignore[<rule>]` on the four torch lines; no pyright config file.
- **D3** Do Stage 3.1. `python qa_loop.py` from inside `phase2/RAG_app/` stops working; run `python -m phase2.RAG_app.qa_loop` from the repo root.
- **D4** Secret rotation (Gemini, Nomic, Weaviate) is already done. Nothing owed; not tracked here.
