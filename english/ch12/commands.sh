# Buddhived (बुद्धिवेद): AI Programming: Chapter 12
# Commands (run in the terminal)

# --- 12.2 FastAPI: turning a model into an API ---
pip install fastapi uvicorn scikit-learn httpx

# --- 12.4 Docker: the same everywhere ---
docker build -t spam-service .
docker run -p 8000:8000 -e SERVICE_KEY=my-secret-key spam-service

# --- 12.8 Coding agents: writing programs with AI ---
ollama launch claude --model qwen3.6:27b     # or: ollama launch opencode

# --- 12.8 Coding agents: writing programs with AI ---
git switch -c expense-difference
pytest                                   # everything green first
ollama launch claude --model qwen3.6:27b
#   to the agent: "make the new test in tests/test_expenses.py pass; do not change other files"
git diff                                 # read every line yourself
pytest && git commit -am "expense_difference tool, with test"

# --- 12.9 Serving models: from one user to many ---
pip install vllm
vllm serve Qwen/Qwen3-8B --max-model-len 8192 --port 8000

# --- 12.10 AI on the phone and at the edge ---
pkg install git cmake clang
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp && cmake -B build && cmake --build build -j 4
./build/bin/llama-cli -m qwen3-1.7b-q4_k_m.gguf -p "Explain the water cycle in two sentences."
