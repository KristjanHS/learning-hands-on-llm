# Phase 1 — Local LLM Experimentation & AI-assisted Coding

In Phase 1 you host **Large Language Models locally** (inside
WSL 2 **or** bare-metal Linux), wire them into notebooks, VS Code and Colab tunnels, then
benchmark them.  The setup commands below are distilled from my shell history.

> **Upstream:** Phase 0 delivered working NVIDIA drivers, CUDA 12.x and a verified
> PyTorch wheel.  *Do **that** first.*

---

## Directory layout

```text
phase1/
├── python_code/              # Python helpers, LangChain wrappers, benchmarks
├── jupyter_notebooks/        # One empty HTML file, no notebooks
├── colab_notebooks/          # Colab -> local tunnel examples
├── batch_and_shell/          # *.sh, *.bat utilities
├── tests/                    # pytest tests
├── configs/                  # Configuration files
└── Gemini_CLI_setup.md       # Gemini CLI setup guide
```

---

## 1. Local LLM Integration

- **Ollama**: The main way I host models here. Scripts in `python_code`:
  - `benchm_ollama_ChatOllama.py`: benchmarks Ollama through the `ChatOllama` class from `langchain_ollama`.
  - `benchm_ollama_local_api_chat.py`: benchmarks the `/api/chat` endpoint.
  - `benchm_ollama_local_v1_chat_compl.py`: benchmarks the OpenAI-compatible `/v1/chat/completions` endpoint.
  - `benchm_ollama_local_v1_compl.py`: benchmarks the OpenAI-compatible `/v1/completions` endpoint.
  - `ollama_api_tags.py`: lists the available models.
- **Oobabooga**: `benchm_oobabooga_v1_compl.py` benchmarks the Text-Generation WebUI over its HTTP API.
- **Colab**: two notebooks I worked from are linked, not copied here, because of their licences: Oobabooga's
  [Colab-TextGen-GPU](https://github.com/oobabooga/textgen/blob/main/Colab-TextGen-GPU.ipynb) and
  [mistral7b_colab](https://github.com/alisio/mistral7b-colab-notebook/blob/main/mistral7b_colab.ipynb).
- **`llama.cpp`**: build instructions with CUDA support are in section 5 of the setup below, for running GGUF models directly.

## 2. Other Python Scripts

- `helper_functions.py`: sends a system prompt and a user prompt to a local Ollama model.
- `check_torch_threads.py`: prints how many CPU threads PyTorch uses; `show_torch_nr_of_threads.py` times a matrix multiplication at different thread counts.
- `windows_ip_in_wsl.py`: gets the Windows host IP from within WSL, for connecting to services running on the host.

## 3. Shell and Batch Scripts

- Scripts for testing Ollama, saving bash history, and managing models.
- Windows batch scripts for running Ollama and converting Hugging Face models.

## 4. Gemini CLI

I used the Google Gemini CLI in WSL for AI-assisted coding: see the [setup guide](Gemini_CLI_setup.md).

---

# Setup and Installation

The rest of this document condenses my Phase 1 `~/.bash_history` into commented blocks, so the
environment can be rebuilt on a fresh Ubuntu (WSL 2 *or* bare metal).

## 0. Prerequisites (system level)

```bash
sudo apt update && sudo apt install -y \
  git curl wget build-essential software-properties-common \
  python3.11 python3.11-venv locales
sudo locale-gen en_US.UTF-8 && sudo update-locale LANG=en_US.UTF-8
```

Set a sane locale early; several Python wheels barf on missing UTF-8.

---

## 1. CUDA 12.5 toolkit inside WSL 2 (optional but recommended)

CUDA 12.5 drops the ancient 525 driver dependency and includes bug-fixed `nvcc`.

```bash
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://developer.download.nvidia.com/compute/cuda/repos/wsl-ubuntu/x86_64/3bf863cc.pub | \
  gpg --dearmor | sudo tee /etc/apt/keyrings/cuda-archive-keyring.gpg >/dev/null

cat <<'LIST' | sudo tee /etc/apt/sources.list.d/cuda-wsl.list
# CUDA 12.5 for WSL Ubuntu

deb [signed-by=/etc/apt/keyrings/cuda-archive-keyring.gpg] https://developer.download.nvidia.com/compute/cuda/repos/wsl-ubuntu/x86_64/ /
LIST

sudo apt update
sudo apt install -y cuda-toolkit-12-5
```

Quick sanity checks:

```bash
nvcc --version        # prints 12.5.###
nvidia-smi            # sees the Windows host GPU
ldconfig -p | grep libcuda.so
```

If an older repo polluted `apt`, clean with:
`sudo rm /etc/apt/sources.list.d/cuda*.list /etc/apt/keyrings/cuda-archive-keyring.gpg`.

---

## 2. Python 3.12 & virtual environments

```bash
sudo add-apt-repository -y ppa:deadsnakes/ppa
sudo apt update && sudo apt install -y python3.12 python3.12-venv python3.12-dev
sudo update-alternatives --install /usr/bin/python3 python3 /usr/bin/python3.12 12

python3 --version        # 3.12.x
python3.12 -m venv .venv # project-local env
source .venv/bin/activate
pip install --upgrade pip
```

---

## 3. Stable CUDA wheel stack (PyTorch 2.5.1 + cu121)

```bash
pip install torch==2.5.1+cu121 \
  torchvision==0.20.1+cu121 \
  torchaudio==2.5.1+cu121 \
  --index-url https://download.pytorch.org/whl/cu121

# Optional newer build once tested
# pip install torch==2.7.1 --index-url https://download.pytorch.org/whl/cu128
```

> **Tip:** pin the exact wheel URL; `pip` loves to "help" by upgrading to mismatched builds.

Extra speed-ups:

```bash
pip install flash-attn --no-build-isolation
```

---

## 4. Local model servers

### 4.1 Ollama

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull mistral
ollama serve > ~/ollama.log 2>&1 &    # background daemon on :11434
```

Smoke test with LangChain:

```bash
pip install -U langchain-ollama
python - <<'PY'
from langchain_ollama import ChatOllama
llm = ChatOllama(model="mistral")
print(llm.invoke("Hello Phase 1"))
PY
```

### 4.2 Text-Generation-WebUI (Oobabooga)

```bash
git clone https://github.com/oobabooga/text-generation-webui.git \
  ~/text-gen-install/text-generation-webui
cd ~/text-gen-install/text-generation-webui
./start_linux.sh             # installs on first run, then UI on http://127.0.0.1:7860
```

Benchmarks live in `phase1/python_code/benchm_*` and compare throughput.

### 4.3 Docker images (headless)

```bash
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
docker exec -it ollama ollama run mistral
```

Good for quick tests without polluting the host env.

---

## 5. Building `llama.cpp` with CUDA backend (optional)

```bash
sudo apt install -y build-essential cmake git ninja-build pkg-config
cd ~/projects && git clone https://github.com/ggml-org/llama.cpp.git
cd llama.cpp && git pull      # ensure an early-2025 or newer revision
cmake -S . -B build -DGGML_CUDA=ON -DCMAKE_CUDA_ARCHITECTURES=86
cmake --build build -j$(nproc)

# quick run
./build/bin/llama-cli -m tiny-stories-phi2.gguf -p "Hello" --n-gpu-layers 20
```

Copy `libllama.so` into WebUI if you need faster GGUF loading.

---

## 6. Jupyter & IPython kernels

```bash
pip install notebook ipykernel nbdime
python -m ipykernel install --user --name=wsl-cuda --display-name "Python 3 (WSL CUDA)"
nbdime config-git --enable          # diff notebooks nicely
```

Optional notebook server hardening lives in `~/.jupyter/jupyter_notebook_config.py`.

---

## 7. VS Code & Dev Tools

```bash
# Essential extensions
code --install-extension ms-python.python
code --install-extension GitHub.copilot
code --install-extension Continue.continue

# Copilot CLI inside WSL
gh extension install github/gh-copilot

# Formatting & linting
pip install black "black[jupyter]" flake8 pre-commit pytest
pre-commit install
```

`Continue` talking to local Ollama on Windows often beats WSL 2 latency. Benchmark.

---

## 8. Git hygiene & large-file ignores

```bash
echo -e "models/\n*.gguf\n.venv/\nlogs/" >> .gitignore
pip install pre-commit && pre-commit install
```

Stash CUDA blobs (`*.so`, `*.out`) into `phase0/bin` or `phase1/bin` and keep the repo lean.

---

## 9. History & backup scripts

```bash
export HISTTIMEFORMAT="%F %T "
history > phase1_commands_with_timestamps.txt

mkdir -p ~/.bash_history_backups
cat <<'SH' > ~/backup_bash_history.sh
#!/usr/bin/env bash
cp ~/.bash_history \
  ~/.bash_history_backups/$(date +"%F_%H%M%S").bash_history
SH
chmod +x ~/backup_bash_history.sh
(crontab -l; echo "0 3 * * * ~/backup_bash_history.sh") | crontab -
```

---

## 10. Troubleshooting checklist

* `nvidia-smi` shows the GPU?  If not, update Windows host driver > 555.
* `nvcc --version` matches PyTorch CUDA (cu121 vs cu128).
* Mixed Torch/xformers builds?  `pip uninstall -y torch xformers` and reinstall pinned wheels.
* Ollama service stuck?  `systemctl status ollama`, `sudo systemctl stop ollama` then `ollama serve`.
* Port 11434 unreachable from Windows?  `ip addr show eth0`, then proxy via `netsh interface portproxy`.
