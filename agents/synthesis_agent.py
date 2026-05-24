import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

def synthesis_node(state):
    combined = "\n".join(state["summaries"])
    prompt = f"""
    Original question: {state['query']}
    
    Information gathered:
    {combined}
    
    Write a comprehensive, well-structured answer based on the above information.
    End with a "Sources used" section.
    """
    response = llm.invoke(prompt)
    return {"final_answer": response.content}
