from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

def get_embeddings():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

def build_vector_store(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    all_chunks = []
    for doc in docs:
        chunks = splitter.split_text(doc["text"])
        all_chunks.extend(chunks)

    embeddings = get_embeddings()
    vector_store = FAISS.from_texts(all_chunks, embeddings)
    vector_store.save_local("faiss_index")
    print(f"✅ Built vector store with {len(all_chunks)} chunks")
    return vector_store

def load_vector_store():
    embeddings = get_embeddings()
    return FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )