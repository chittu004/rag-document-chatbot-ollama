# 📌 RAG Document Chatbot (Ollama + Qdrant)

## 🔥 Key Highlights

* Fully **offline RAG system** using local LLM (Ollama)
* High-performance **semantic search with Qdrant**
* Supports **PDF-based question answering with citations**
* Designed for **real-world document analysis use cases**

---

## 🚀 Overview

This project is a **Retrieval-Augmented Generation (RAG) chatbot** that answers questions from PDF documents using a local Large Language Model (LLM).

It combines:

* **Vector search (Qdrant)** for retrieving relevant document chunks
* **LLM reasoning (Ollama)** for generating accurate responses

👉 The system works entirely **offline**, making it suitable for **secure, private, and enterprise applications**.

---

## 💡 What This Project Solves

Searching through large documents manually is time-consuming.

This project enables users to:

* Ask natural language questions
* Retrieve relevant information instantly
* Get context-aware answers with references

---

## 🧠 Features

* 📄 PDF document ingestion and processing
* 🔍 Semantic search using vector embeddings
* 🤖 Local LLM responses using Ollama
* 📌 Page-level citation support
* ⚡ Fast retrieval using Qdrant vector database
* 🌐 Simple web interface
* 🔒 Fully local (no external APIs required)

---

## 🛠️ Tech Stack

* **Backend:** FastAPI (Python)
* **Vector Database:** Qdrant
* **Embeddings:** FastEmbed
* **LLM:** Ollama (Gemma / LLaMA models)
* **Document Processing:** PyPDF
* **Containerization:** Docker

---

## 📂 Project Structure

```
rag-document-chatbot-ollama/
│── app/
│   ├── main.py
│   ├── ingest.py
│   ├── rag.py
│
│── data/
│   └── sample.pdf
│
│── results/
│   ├── ui.png
│   ├── query.png
│   ├── output.png
│
│── requirements.txt
│── README.md
│── .gitignore
```

---

## 📷 Output / Demo

### User Interface

![UI](results/ui.png)

### Query Example

![Query](results/query.png)

### Response Output

![Output](results/output.png)

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/chittu004/rag-document-chatbot-ollama
cd rag-document-chatbot-ollama
```

---

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3️⃣ Start Qdrant

```bash
docker run -p 6333:6333 qdrant/qdrant
```

---

### 4️⃣ Start Ollama

```bash
ollama run gemma3:4b
```

> You can also use: `llama3`

---

### 5️⃣ Add PDF Documents

Place PDFs inside:

```
data/
```

---

### 6️⃣ Run Ingestion

```bash
python app/ingest.py
```

---

### 7️⃣ Run Application

```bash
uvicorn app.main:app --reload
```

---

### 8️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---

## ⚙️ How It Works

```
PDF → Chunking → Embeddings → Qdrant → Retrieval → Ollama → Response
```

---

## 🎯 Why This Project

* Demonstrates a **real-world RAG pipeline**
* Shows integration of **LLM + Vector Database**
* Works **offline (important for enterprise use cases)**
* Highlights **end-to-end AI system design skills**

---

## 📌 Future Improvements

* 🎨 Streamlit / React UI
* 🌍 Multi-document support
* 🚀 API deployment (Docker / Cloud)
* 🔐 Authentication system
* 📊 Logging & monitoring

---

## 🙌 Acknowledgements

* Qdrant
* Ollama
* FastAPI

---

## 📬 Contact

**Chittrarasu K**
📍 Chennai, India
🔗 https://linkedin.com/in/chittrarasu-k-396545251

---

⭐ If you found this project useful, consider giving it a star!
