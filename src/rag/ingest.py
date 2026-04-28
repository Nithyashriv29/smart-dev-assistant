import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# 📂 Correct paths
DOCS_PATH = "src/rag/docs"
VECTORSTORE_PATH = "vectorstore"


def ingest_docs():
    docs = []

    # -------------------------------
    # STEP 1: Load all .txt files
    # -------------------------------
    if not os.path.exists(DOCS_PATH):
        print(f"❌ Docs folder not found: {DOCS_PATH}")
        return

    for file in os.listdir(DOCS_PATH):
        if file.endswith(".txt"):
            file_path = os.path.join(DOCS_PATH, file)
            try:
                loader = TextLoader(file_path, encoding="utf-8")
                loaded_docs = loader.load()
                docs.extend(loaded_docs)
                print(f"✅ Loaded: {file}")
            except Exception as e:
                print(f"⚠️ Error loading {file}: {e}")

    if not docs:
        print("❌ No documents loaded.")
        return

    # -------------------------------
    # STEP 2: Smart Chunking
    # -------------------------------
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=200,
        chunk_overlap=40
    )

    split_docs = splitter.split_documents(docs)
    print(f"📄 Total chunks created: {len(split_docs)}")

    # -------------------------------
    # STEP 3: Embeddings
    # -------------------------------
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # -------------------------------
    # STEP 4: Create Vector DB
    # -------------------------------
    vectorstore = FAISS.from_documents(split_docs, embeddings)

    # -------------------------------
    # STEP 5: Save
    # -------------------------------
    vectorstore.save_local(VECTORSTORE_PATH)
    print(f"✅ Vectorstore saved at: {VECTORSTORE_PATH}")


if __name__ == "__main__":
    ingest_docs()