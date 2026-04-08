# 📄 AI Multi-Document Chatbot

🚀 **LangChain Components + FAISS + Groq + Streamlit = Multi-Document RAG Chatbot**

---

## 🧠 Overview

This project is an **AI-powered chatbot** that allows users to upload multiple PDF documents and ask questions based on their content.

It uses **Retrieval-Augmented Generation (RAG)** to fetch relevant information from documents and generate accurate answers using a fast LLM.

---

## ✨ Features

* 📂 Upload multiple PDF files
* 🔍 Semantic search using embeddings
* 🧠 Context-aware answers (RAG)
* ⚡ Fast responses using Groq LLM
* 🧩 Modular LangChain components
* 💻 Simple and clean Streamlit UI

---

## 🏗️ Tech Stack

* **LangChain (Core + Community + Components)**
* **Groq API (LLM)**
* **FAISS (Vector Database)**
* **HuggingFace Embeddings**
* **Streamlit (Frontend UI)**
* **Python**

---

## 📁 Project Structure

```
ai-doc-chatbot/
│
├── app.py
├── config.py
├── requirements.txt
├── .env
│
├── components/
│   ├── loader.py
│   ├── splitter.py
│   ├── embeddings.py
│   ├── vectorstore.py
│   ├── retriever.py
│   ├── llm.py
│   └── chain.py
│
└── utils/
    └── helpers.py
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/ai-doc-chatbot.git
cd ai-doc-chatbot
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

---

### 4️⃣ Setup environment variables

Create a `.env` file:

```env
GROQ_API_KEY=your_api_key_here
```

---

## 🚀 Run the App

```bash
streamlit run app.py
```

---

## 🧠 How It Works

1. 📄 Upload PDF documents
2. ✂️ Text is split into chunks
3. 🔢 Converted into embeddings
4. 🗄️ Stored in FAISS vector database
5. 🔍 Relevant chunks retrieved
6. 🤖 LLM generates answer

---

## 🔄 Architecture (RAG Pipeline)

```
PDF → Loader → Splitter → Embeddings → FAISS → Retriever
                                              ↓
User Query → LLM → Answer
```

---

## ⚠️ Common Issues

### ❌ Model Decommissioned Error

👉 Update model in `config.py`:

```python
MODEL_NAME = "llama-3.3-70b-versatile"
```

---

### ❌ Module Errors

```bash
pip install langchain-core langchain-community langchain-text-splitters langchain-groq
```

---

## 🔥 Future Improvements

* 💬 Chat history (memory)
* 🧠 Multi-agent system (LangGraph)
* 🌐 Web search integration
* 📊 Document summarization
* ☁️ Deployment (Streamlit Cloud / Render)

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork and improve the project.

---

## 📜 License

This project is licensed under the MIT License.

---

## 🙌 Acknowledgements

* LangChain
* Groq
* HuggingFace
* Streamlit

---

## 💡 Author

**Siva Balan G**
🚀 Aspiring AI Engineer | GenAI Developer

---
"# ai-doc-chatbot" 
