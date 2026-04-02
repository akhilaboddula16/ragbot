# =========================
# rag_bot.py
# =========================

# 1️⃣ Import required libraries
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_community.chat_models import ChatOllama

# -------------------------
# 2️⃣ Document Loading
# -------------------------
directory_loader = DirectoryLoader(
    path="Data",        # folder containing PDFs
    glob="*.pdf",
    loader_cls=PyPDFLoader
)

documents = directory_loader.load()
print(f"Number of documents loaded: {len(documents)}")

# -------------------------
# 3️⃣ Chunking / Splitting
# -------------------------
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,     # bigger chunks for better context
    chunk_overlap=100
)
chunks = text_splitter.split_documents(documents)
print(f"Number of chunks created: {len(chunks)}")

# -------------------------
# 4️⃣ Embeddings
# -------------------------
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# -------------------------
# 5️⃣ Vector Store (FAISS)
# -------------------------
vector_store = FAISS.from_documents(chunks, embedding)

# Optional: save FAISS index to disk for future runs
vector_store.save_local("faiss_index")

# Reload FAISS later (faster startup)
vector_store = FAISS.load_local(
    "faiss_index",
    embedding,
    allow_dangerous_deserialization=True
)

# Retriever using Max Marginal Relevance (MMR) for better results
retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={"k": 5, "fetch_k": 10}
)

# -------------------------
# 6️⃣ LLM
# -------------------------
llm = ChatOllama(
    model="qwen2.5",
    temperature=0.2
)

# -------------------------
# 7️⃣ Chat History
# -------------------------
chat_history = []

# -------------------------
# 8️⃣ Ask Function
# -------------------------
def ask_question(query: str):
    global chat_history

    # Retrieve top documents with scores
    docs_and_scores = vector_store.similarity_search_with_score(query, k=3)
    docs = [doc for doc, _ in docs_and_scores]

    # Build context
    context = "\n\n".join([doc.page_content for doc in docs])
    history_text = "\n".join(chat_history)

    # Construct prompt for LLM
    final_prompt = f"""
You are a class teacher.

STRICT RULES:
- Answer ONLY using the provided context.
- Use at most 3 sentences.
- If not found, say "I don't know."

Previous conversation:
{history_text}

Context:
{context}

Question:
{query}
"""

    # Get LLM response
    response = llm.invoke(final_prompt)

    # Save conversation
    chat_history.append(f"User: {query}")
    chat_history.append(f"Assistant: {response.content}")

    # Prepare sources
    sources = []
    seen = set()
    for doc, score in docs_and_scores:
        source = doc.metadata.get("source")
        page = doc.metadata.get("page")
        key = (source, page)
        if key not in seen:
            sources.append({"file": source, "page": page + 1, "score": float(score)})
            seen.add(key)

    # Return structured answer + sources
    return {"answer": response.content, "sources": sources}

# -------------------------
# 9️⃣ Example Queries
# -------------------------
if __name__ == "__main__":
    result1 = ask_question("What is AI?")
    print("\nAnswer:", result1["answer"])
    print("Sources:", result1["sources"])

    result2 = ask_question("What are AI applications?")
    print("\nAnswer:", result2["answer"])
    print("Sources:", result2["sources"])
