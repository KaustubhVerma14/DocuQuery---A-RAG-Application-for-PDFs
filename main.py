from dotenv import load_dotenv

from src.loader import load_pdf
from src.chunking import split_documents
from src.embeddings import get_embeddings
from src.vector_store import create_vector_store
from src.retriever import get_retriever
from src.rag_pipeline import create_qa_chain

# Load API key
load_dotenv()

# Step 1: Load PDF
docs = load_pdf("data/sample.pdf")

# Step 2: Chunking
chunks = split_documents(docs)

print("Number of chunks:", len(chunks))

# Step 3: Embeddings
embeddings = get_embeddings()

# Step 4: Vector DB
db = create_vector_store(chunks, embeddings)

# Step 5: Retriever
retriever = get_retriever(db)

# Step 6: RAG Pipeline
qa = create_qa_chain(retriever)

# Step 7: Query
query = "What are his technical skills?"
response = qa.invoke(query)

answer = response.replace("  ", "\n")
print("\nClean Answer:\n")
print(answer)