# 📄 DocuQuery – RAG-Based PDF Chatbot

DocuQuery is a Retrieval-Augmented Generation (RAG) application that allows users to upload PDF documents and ask questions based on their content. It uses embeddings, vector search, and a language model to provide accurate, context-aware answers.

---

## 🚀 Features

* 📂 Upload any PDF document
* 🔍 Semantic search using embeddings
* 🤖 Question answering using RAG pipeline
* 🌐 Simple and clean Flask-based UI
* ⚡ Fully local setup (no paid APIs required)

---

## 🧠 How It Works

1. PDF is loaded and split into chunks
2. Chunks are converted into embeddings
3. Stored in a vector database (FAISS)
4. User query is matched with relevant chunks
5. LLM generates answer based on retrieved context

---

## 🛠️ Tech Stack

* Python
* Flask
* LangChain
* FAISS (Vector Store)
* HuggingFace Transformers

---

## 📁 Project Structure

```
rag_project/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── loader.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── rag_pipeline.py
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/your-username/docuquery.git
cd docuquery
```

### 2. Create virtual environment

```
python -m venv venv
```

### 3. Activate environment

```
venv\Scripts\activate
```

### 4. Install dependencies

```
pip install -r requirements.txt
```

### 5. Run the application

```
python app.py
```

### 6. Open in browser

```
http://127.0.0.1:5000/
```

---

## 💡 Usage

1. Upload a PDF file
2. Ask questions related to the document
3. Get context-aware answers instantly

---

## ⚠️ Notes

* Large PDFs may take time to process
* First run may download ML models
* Works fully offline after setup

---

## 🌟 Future Improvements

* Chat history support
* Better UI (ChatGPT-style interface)
* Multi-document support
* Deployment (Render / AWS / HuggingFace Spaces)

---

## 🙌 Author

**Kaustubh Verma**
B.Tech CSE (AI & ML)

---

## ⭐ If you like this project

Give it a star ⭐ on GitHub!
