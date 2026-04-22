import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

all_docs = []

for root, dirs, files in os.walk("data"):
    for file in files:
        if file.endswith(".md"):
            file_path = os.path.join(root, file)
            print(f"Loading: {file_path}")
            
            loader = TextLoader(file_path, encoding="utf-8")
            docs = loader.load()
            all_docs.extend(docs)

print(f"Total documents loaded: {len(all_docs)}")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(all_docs)

print(f"Total chunks created: {len(chunks)}")

# ✅ FREE embeddings
embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectordb = Chroma.from_documents(
    chunks,
    embedding,
    persist_directory="db"
)

vectordb.persist()

print("✅ Data ingestion completed successfully!")