import streamlit as st
import os
from rag.ingestion  import load_docs_from_folder
from rag.embeddings import build_vector_store, load_vector_store
from agents.graph   import build_graph

st.set_page_config(page_title="Research Assistant", page_icon="🔍")
st.title("🔍 Multi-Agent Research Assistant")
st.caption("Powered by Groq (free) + HuggingFace embeddings (free)")

# Sidebar — upload and index documents
with st.sidebar:
    st.header("📂 Documents")

    source = st.radio("Load documents from:", ["Local data/ folder", "AWS S3"])

    if st.button("Index documents"):
        with st.spinner("Loading and indexing..."):
            if source == "AWS S3":
                from rag.ingestion import load_docs_from_s3
                docs = load_docs_from_s3()
            else:
                from rag.ingestion import load_docs_from_folder
                docs = load_docs_from_folder("data/")

            if docs:
                build_vector_store(docs)
                st.success(f"✅ Indexed {len(docs)} documents!")
            else:
                st.warning("No documents found.")

    st.markdown("---")
    st.markdown("**S3 bucket:** " + os.getenv("AWS_BUCKET_NAME", "not set"))

# Main area — research query
query = st.text_input("Enter your research question:", placeholder="e.g. What is machine learning?")

if st.button("🚀 Research", type="primary") and query:
    if not os.path.exists("faiss_index"):
        st.error("Please index your documents first using the sidebar button.")
    else:
        graph = build_graph()
        
        with st.status("Agents working...", expanded=True) as status:
            st.write("🧠 Coordinator breaking down query...")
            st.write("🔍 Retrieval agent searching documents...")
            st.write("📝 Summary agent summarising chunks...")
            st.write("✨ Synthesis agent writing final answer...")
            result = graph.invoke({
                "query": query,
                "sub_queries": [],
                "retrieved_chunks": [],
                "summaries": [],
                "final_answer": "",
                "sources": []
            })
            status.update(label="✅ Done!", state="complete")

        with st.expander("🧠 Agent Reasoning Trace"):
            st.write("**Sub-questions generated:**")
            for q in result.get("sub_queries", []):
                st.write(f"• {q}")
            st.write("**Chunks retrieved:**")
            for chunk in result.get("retrieved_chunks", [])[:3]:
                st.write(f"> {chunk[:200]}...")

        st.subheader("📋 Final Answer")
        st.write(result["final_answer"])
        