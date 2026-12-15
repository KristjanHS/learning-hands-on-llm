# ----------- Makefile for phase0-check (Stage 0) -----------

# Python & environment (run from phase0/: `make -C phase0 <target>`)
VENV := $(CURDIR)/.venv
PYTHON := $(VENV)/bin/python
PYTHON_EXECUTABLE ?= python3

# Default: help
.DEFAULT_GOAL := help

# ----------- Commands -----------

help:  ## Show available commands
	@grep -E '^[a-zA-Z_-]+:.*?##' $(MAKEFILE_LIST) | \
		awk 'BEGIN {FS = ":.*?##"}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

venv:  ## Create and activate virtual environment
	$(PYTHON_EXECUTABLE) -m venv $(VENV)
	$(VENV)/bin/pip install --upgrade pip
	$(VENV)/bin/pip install -r requirements.txt

check-venv:
	@test -d $(VENV) || (echo "❌ Virtual environment not found. Run \`make venv\` first." && exit 1)

gpu-check: check-venv  ## Run GPU availability test
	$(PYTHON) -m pytest tests/test_torch_gpu.py

python-path:  ## Print the detected Python path
	$(PYTHON) python_scripts/show_WSL_python_path.py

cuda-devicecount:  check-venv  ## Run compiled CUDA binary (detect device count)
	./bin/test_WSL_Cuda_devicecount

cuda-compile:  check-venv ## Recompile CUDA test binary
	mkdir -p bin
	nvcc cuda/test_WSL_Cuda_devicecount.cu -o bin/test_WSL_Cuda_devicecount

jupyter:  check-venv ## Start Jupyter Notebook server
	$(VENV)/bin/jupyter notebook

clean:  ## Remove compiled files and cache
	rm -rf __pycache__ */__pycache__ *.pyc *.o *.out
	rm -f bin/test_WSL_Cuda_devicecount
