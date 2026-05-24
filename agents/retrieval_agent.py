from rag.retriever import get_relevant_chunks
from rag.embeddings import load_vector_store

def retrieval_node(state):
    try:
        vs = load_vector_store()
        all_chunks = []
        for sub_q in state["sub_queries"]:
            chunks = get_relevant_chunks(sub_q, vs, k=3)
            all_chunks.extend(chunks)
        return {"retrieved_chunks": all_chunks}
    except Exception as e:
        print(f"Retrieval error: {e}")
        return {"retrieved_chunks": ["No documents found. Please add PDFs to the data/ folder."]}