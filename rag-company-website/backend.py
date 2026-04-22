from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.llms import HuggingFacePipeline
from transformers import pipeline
from rbac import check_access

# ✅ Use FREE embeddings (same as ingest)
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectordb = Chroma(
    persist_directory="db",
    embedding_function=embedding
)

retriever = vectordb.as_retriever()

# ✅ Local LLM (no OpenAI needed)
pipe = pipeline(
    "text-generation",
    model="google/flan-t5-base",
    max_length=512
)

llm = HuggingFacePipeline(pipeline=pipe)


def get_response(query, role):
    if not check_access(role, query):
        return "❌ Access Denied"

    docs = retriever.get_relevant_documents(query)
    context = " ".join([doc.page_content for doc in docs])

    # ✅ FIXED PROMPT (multiline safe)
    prompt = f"""
You are an AI assistant for a company.

Answer ONLY using the context below.
If answer is not present, say "I don't know".

Context:
{context}

Question:
{query}

Answer:
"""

    response = llm.invoke(prompt)

    return response