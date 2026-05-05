from flask import Flask, render_template, request
import os

from src.loader import load_pdf
from src.chunking import split_documents
from src.embeddings import get_embeddings
from src.vector_store import create_vector_store
from src.retriever import get_retriever
from src.rag_pipeline import create_qa_chain

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# 🔹 Default pipeline (sample.pdf)
docs = load_pdf("data/sample.pdf")
chunks = split_documents(docs)
embeddings = get_embeddings()
db = create_vector_store(chunks, embeddings)
retriever = get_retriever(db)
qa = create_qa_chain(retriever)


@app.route("/", methods=["GET", "POST"])
def home():
    global qa

    answer = ""

    # 📄 Handle PDF upload
    if request.method == "POST" and "pdf" in request.files:
        file = request.files["pdf"]

        if file and file.filename.endswith(".pdf"):
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)

            # 🔥 Load uploaded PDF
            docs = load_pdf(filepath)
            print("Docs:", len(docs))

            if not docs:
                return render_template("index.html", answer="❌ Could not read PDF")

            chunks = split_documents(docs)
            print("Chunks:", len(chunks))

            if not chunks:
                return render_template("index.html", answer="❌ No text found in PDF (maybe scanned)")

            # 🔥 Rebuild RAG pipeline
            embeddings = get_embeddings()
            db = create_vector_store(chunks, embeddings)
            retriever = get_retriever(db)
            qa = create_qa_chain(retriever)

            answer = "✅ PDF uploaded successfully! Now ask your question."

    # ❓ Handle question
    if request.method == "POST" and "query" in request.form:
        query = request.form.get("query")

        if query:
            response = qa.invoke(query)
            answer = response.strip()

    return render_template("index.html", answer=answer)


if __name__ == "__main__":
    app.run(debug=True)