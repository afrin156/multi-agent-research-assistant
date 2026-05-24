import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

def summary_node(state):
    summaries = []
    for chunk in state["retrieved_chunks"]:
        prompt = f"Summarise this text in 2 clear sentences:\n\n{chunk}"
        response = llm.invoke(prompt)
        summaries.append(response.content)
    return {"summaries": summaries}
