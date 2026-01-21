# Local Multimodal RAG with Qwen3-VL & Qdrant

A fully **local**, **privacy-first** **Multimodal Retrieval-Augmented Generation (RAG)** system that lets you **search your personal image collection using natural language**—no cloud, no API keys, no data leakage.

Upload photos, diagrams, screenshots, or scanned documents, and ask questions.

All AI processing happens **on your machine**, powered by lightweight open models and efficient tooling.

---

## 🚀 Key Features

- **🖼️ Local Vision Intelligence**: Uses `qwen3-vl:2b` (a compact 2B vision-language model) to generate rich textual descriptions of images.
- **🔍 Semantic Vector Search**: Leverages `nomic-embed-text` to embed visual semantics into a **768-dimensional vector space** for fast, accurate retrieval.
- **🔒 Privacy-First by Design**: No internet required after setup. Your images never leave your device.
- **🖱️ Interactive UI**: Clean, intuitive **Streamlit** interface for uploading, browsing, and searching.
- **⚡ Lightweight & Efficient**: Built for **consumer hardware** (even laptops!) using quantized models, Docker, and the ultra-fast `uv` package manager.

---

## 🛠️ Tech Stack

| Component             | Tool                                                                 |
|----------------------|----------------------------------------------------------------------|
| **AI Inference**     | [Ollama](https://ollama.com/) – runs `qwen3-vl:2b` and `nomic-embed-text` locally |
| **Vector Database**  | [Qdrant](https://qdrant.tech/) – high-performance similarity search in Docker |
| **Frontend**         | [Streamlit](https://streamlit.io/) – zero-frontend Python web app    |
| **Runtime**          | Python 3.12+ (recommended in **WSL2** on Windows)                    |
| **Dependency Mgmt**  | [uv](https://github.com/astral-sh/uv) – 10–100x faster than pip      |

---

## 🏗️ Architecture Overview

1. **📤 Upload**  
   User uploads an image via the Streamlit UI.

2. **🧠 Describe**  
   Ollama runs `qwen3-vl:2b` to analyze the image and output a **detailed semantic caption** (e.g., *"A photo of a cluttered garage with a red toolbox on a metal shelf"*).

3. **🔢 Embed**  
   The caption is passed to `nomic-embed-text`, which converts it into a **768-dim vector** (a point in semantic space).

4. **💾 Store**  
   Qdrant saves this vector along with metadata (original image path, caption, timestamp) as a single searchable point.

5. **🔎 Retrieve**  
   When you type a query (e.g., *"red toolbox"*), it’s embedded the same way → Qdrant finds the **mathematically closest vectors** → returns matching images.

> ✨ **Result**: You search images by *meaning*, not filenames or tags.

---

## 🚦 Getting Started

### 1. Prerequisites

- **Windows**: Install [Docker Desktop](https://www.docker.com/products/docker-desktop/) with **WSL2 backend enabled**.
- Install [Ollama for Windows](https://ollama.com/download/OllamaSetup.exe).
- Pull the required models:
  ```bash
  ollama pull qwen3-vl:2b
  ollama pull nomic-embed-text
  ```

> 💡 **Note**: On WSL2, ensure Ollama is accessible by setting:  
> ```bash
> export OLLAMA_HOST=0.0.0.0
> ```

---

### 2. Launch Qdrant

Start the vector database in Docker:
```bash
docker run -d --name qdrant_rag -p 6333:6333 -p 6334:6334 qdrant/qdrant
```

Verify it’s running at: http://localhost:6333/dashboard

---

### 3. Install & Run the App

```bash
# Clone the project
git clone https://github.com/your-username/local-multimodal-RAG.git
cd local-multimodal-RAG

# Create virtual environment & install deps (using uv)
uv venv
source .venv/bin/activate  # On Windows (WSL): source .venv/bin/activate
uv pip install -r requirements.txt

# Launch the Streamlit app
streamlit run app.py
```

Your browser will open automatically at `http://localhost:8501`.

---

## 🚨 Troubleshooting

| Issue | Solution |
|------|--------|
| **`ConnectionRefusedError` to Ollama** | Ensure Ollama is running in Windows. In WSL2, set `OLLAMA_HOST=0.0.0.0` before launching the app. |
| **Qdrant container not found** | Run `docker ps` to check if `qdrant_rag` is active. Restart with `docker start qdrant_rag` if needed. |
| **Slow inference** | First run may be slow (model loading). Subsequent queries are faster. Consider closing other GPU-heavy apps. |
| **uv command not found** | Install via: `pip install uv` or use the [standalone installer](https://github.com/astral-sh/uv#installation). |

---

## 🧪 Try It Out

1. Upload a few personal images (screenshots, photos, scans).
2. Wait ~5–10 seconds per image for analysis.
3. Type a natural language query:  
   - *"diagrams with arrows"*  
   - *"images containing text"*  
   - *"photos of outdoor scenes"*
4. See relevant results appear instantly!

---

## 🙌 Why This Matters

> Most RAG systems ignore **visual knowledge**. But in real life, so much insight lives in **images**—not just text.  
> This project proves you can build a **private, multimodal assistant** on your own laptop in 2026.

No cloud. No tracking. Just **your data, your AI**.

---

**Search what you see. Understand what you store.**