import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",  # free and fast
    api_key=os.getenv("GROQ_API_KEY")
)

def coordinator_node(state):
    prompt = f"""
    Break this research query into exactly 3 focused sub-questions.
    Return ONLY a numbered list, nothing else.
    
    Query: {state['query']}
    """
    response = llm.invoke(prompt)
    lines = [l.strip() for l in response.content.split("\n") if l.strip() and l[0].isdigit()]
    return {"sub_queries": lines}
