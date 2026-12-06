# बुद्धिवेद: एआई प्रोग्रामिङ्ग: अध्याय 12
# कमाण्ड (टर्मिनल में चलाएँ)

# --- 12.2 FastAPI: मॉडल को API बनाना ---
pip install fastapi uvicorn scikit-learn

# --- 12.4 Docker: हर जगह एक-सा ---
docker build -t spam-seva .
docker run -p 8000:8000 -e SEVA_KUNJI=meri-gupt-kunji spam-seva

# --- 12.8 कोडिङ्ग-एजेण्ट: एआई के साथ प्रोग्राम लिखना ---
ollama launch claude --model qwen3.6:27b     # या: ollama launch opencode

# --- 12.8 कोडिङ्ग-एजेण्ट: एआई के साथ प्रोग्राम लिखना ---
git switch -c kharch-antar
pytest                                   # पहले सब हरा हो
ollama launch claude --model qwen3.6:27b
#   एजेण्ट से: "tests/test_kharch.py का नया टेस्ट पास कराओ; दूसरी फ़ाइलें मत बदलो"
git diff                                 # हर पङ्क्ति स्वयं पढ़ो
pytest && git commit -am "kharch_antar उपकरण, टेस्ट सहित"

# --- 12.9 मॉडल परोसना: एक से अनेक उपयोगकर्ता ---
pip install vllm
vllm serve Qwen/Qwen3-8B --max-model-len 8192 --port 8000

# --- 12.10 फ़ोन और किनारे पर एआई ---
pkg install git cmake clang
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp && cmake -B build && cmake --build build -j 4
./build/bin/llama-cli -m qwen3-1.7b-q4_k_m.gguf -p "पानी का चक्र दो वाक्यों में समझाओ।"
