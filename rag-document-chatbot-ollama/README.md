📌 **RAG Document Chatbot (Ollama + Qdrant)**



🚀 **Overview**


This project is a **Retrieval-Augmented Generation (RAG) chatbot** that answers questions from PDF documents using a local Large Language Model (LLM). It combines **vector search (Qdrant)** with **LLM reasoning (Ollama)** to generate accurate, context-aware answers with source references.

This system is designed to work fully **offline**, making it suitable for secure and private document analysis.

\---



🧠 **Features**



• 📄 PDF document ingestion and processing

• 🔍 Semantic search using vector embeddings

• 🤖 Local LLM responses using Ollama

• 📌 Page-level citation support

• ⚡ Fast retrieval using Qdrant vector database

• 🌐 Simple web interface using FastAPI

• 🔒 Fully local (no external API required)



\---



🛠️ **Tech Stack**



• **Backend:** FastAPI (Python)

• **Vector Database:** Qdrant

• **Embeddings:** FastEmbed

• **LLM:** Ollama (Gemma / LLaMA models)

• **Document Processing:** PyPDF

• **Other Tools:** Docker



\---



📂 **Project Structure**





rag-document-chatbot-ollama/

│── app/

│   ├── main.py          # FastAPI app (UI + endpoints)

│   ├── ingest.py        # PDF ingestion \& chunking

│   ├── rag.py           # Retrieval + LLM logic

│

│── data/

│   └── sample.pdf       # Example document

│

│── requirements.txt

│── README.md

│── .gitignore





\---



⚙️ **Setup Instructions**



1️⃣ **Clone the Repository**



git clone https://github.com/yourusername/rag-document-chatbot-ollama

cd rag-document-chatbot-ollama



\---



2️⃣ **Install Dependencies**



pip install -r requirements.txt



\---



3️⃣ **Start Qdrant (Vector Database)**



docker run -p 6333:6333 qdrant/qdrant



\---



4️⃣ **Start Ollama (Local LLM)**



ollama run gemma3:4b



> You can also use other models like 'llama3'



\---



5️⃣ **Add PDF Documents**



Place your PDF files inside the 'data/' folder:



data/



\---



6️⃣ **Run Ingestion Pipeline**



python app/ingest.py



This will:



• Read PDF files

• Split into chunks

• Generate embeddings

• Store them in Qdrant



\---



7️⃣ **Start the Application**



uvicorn app.main:app --reload



\---



8️⃣ **Open in Browser**



http://127.0.0.1:5000 



\---



💬 **Example Usage**



Ask questions like:



• "What is the main topic of the document?"

• "Summarize the key points"

• "Explain the concept discussed on page 3"



👉 The system retrieves relevant chunks and generates answers with context.



\---



📊 **Architecture**



PDF → Chunking → Embeddings → Qdrant → Retrieval → Ollama → Response



\---



📌 **Future Improvements**



• 🎨 Streamlit or React UI

• 🌍 Multi-document support

• 🚀 API deployment (Docker / Cloud)

• 🔐 Authentication system

• 📊 Logging \& monitoring



\---



🙌 **Acknowledgements**



• Qdrant (Vector Database)

• Ollama (Local LLM runtime)

• FastAPI (Backend framework)



\---



📬 **Contact**



**Chittrarasu K**

📍 Chennai, India

🔗 LinkedIn: https://linkedin.com/in/chittrarasu-k-396545251



\---



⭐ If you found this project useful, consider giving it a star!



