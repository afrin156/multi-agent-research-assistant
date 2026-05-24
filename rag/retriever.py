def get_relevant_chunks(query, vector_store, k=5):
    docs = vector_store.similarity_search(query, k=k)
    return [doc.page_content for doc in docs]