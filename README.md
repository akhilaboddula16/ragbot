# 📚 RAG PDF Chatbot (Streamlit + LangChain + Ollama)

A powerful **Retrieval-Augmented Generation (RAG)** chatbot that allows users to ask questions from PDF documents and get accurate, context-based answers using **LangChain, FAISS, and Streamlit**.

---

## 🚀 Overview

This project builds an intelligent chatbot that:

* Reads PDF documents
* Converts them into embeddings
* Stores them in a vector database (FAISS)
* Retrieves relevant chunks based on user queries
* Uses an LLM (**Qwen via Ollama**) to generate answers strictly from the document context

---

## ✨ Features

* 📄 **PDF Document Processing**
* 🔍 **Semantic Search with FAISS**
* 🤖 **LLM-powered Answers (Qwen via Ollama)**
* 💬 **Interactive Chat UI (Streamlit)**
* 📌 **Source Attribution (file + page number)**
* 🧠 **Conversation Memory**
* ⚡ **Fast Local Inference (no API cost)**

---

## 🏗️ Architecture

```
User Query
   ↓
Retriever (FAISS)
   ↓
Relevant Document Chunks
   ↓
LLM (Qwen via Ollama)
   ↓
Final Answer + Sources
```

---

## 📁 Project Structure

```
project/
│
├── main.py              # Core RAG pipeline
├── app.py               # Streamlit UI
├── data/                # PDF documents
├── faiss_index/         # Vector database (auto-generated)
├── requirements.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation Guide

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/rag-chatbot.git
cd rag-chatbot
```

---

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

#### Activate Environment

**Windows:**

```bash
venv\Scripts\activate
```

**Mac/Linux:**

```bash
source venv/bin/activate
```

---

### 3️⃣ Install Python Dependencies

```bash
pip install -r requirements.txt
```

---

## 🤖 Ollama Setup (IMPORTANT)

This project uses the **Qwen model via Ollama**, which runs locally.

### 🔹 Install Ollama

Download from: https://ollama.com/download

---

### 🔹 Pull the Qwen Model

```bash
ollama pull qwen2.5
```

---

### 🔹 Run the Model

```bash
ollama run qwen2.5
```

Keep this running in the background.

---

## ▶️ Running the Application

```bash
python -m streamlit run app.py
```

The app will open in your browser:

```
http://localhost:8501
```

---

## 📄 Adding Your Own PDFs

1. Place your PDF files inside the `data/` folder
2. Restart the application
3. FAISS index will be created automatically

---

## 🔍 How It Works

### 1. Document Loading

* PDFs are loaded using `PyPDFLoader`

### 2. Text Splitting

* Documents are split into chunks for better retrieval

### 3. Embeddings

* Uses `sentence-transformers/all-MiniLM-L6-v2`

### 4. Vector Storage

* FAISS stores embeddings for fast similarity search

### 5. Retrieval

* Top relevant chunks are retrieved using similarity search

### 6. LLM Generation

* Qwen model generates answers using only retrieved context

---

## ⚠️ Important Notes

* First run may take time (index creation)
* Ensure Ollama is running before starting Streamlit
* Large PDFs may increase processing time
* FAISS index is stored locally and ignored in Git

---

## 🧪 Example Queries

* "What is Artificial Intelligence?"
* "Explain machine learning applications"
* "Summarize chapter 2"

---

## 📌 Limitations

* Answers depend strictly on provided PDFs
* No internet access
* Requires local Ollama setup

---

## 🔮 Future Improvements

* 📤 Upload PDFs via UI
* ⚡ Switch to Groq/OpenAI for faster responses
* 🧠 Add conversational memory chains
* 🔍 Hybrid search (BM25 + FAISS)
* 🎤 Voice input support

---

## 🛠️ Tech Stack

* **LangChain**
* **FAISS**
* **HuggingFace Embeddings**
* **Streamlit**
* **Ollama (Qwen model)**

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a new branch
3. Commit your changes
4. Open a pull request

---

## 📜 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

**Your Name**

---

## ⭐ Support

If you like this project:

* ⭐ Star the repo
* 🍴 Fork it
* 📢 Share it

---

## 💡 Tip

For easier deployment and no local setup, consider replacing Ollama with:

* Groq API ⚡
* OpenAI API 🌐

---

Happy Coding 🚀
