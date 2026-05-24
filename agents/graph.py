from langgraph.graph import StateGraph, END
from agents.coordinator     import coordinator_node
from agents.retrieval_agent import retrieval_node
from agents.summary_agent   import summary_node
from agents.synthesis_agent import synthesis_node
from agents.state           import ResearchState

def build_graph():
    graph = StateGraph(ResearchState)
    graph.add_node("coordinator", coordinator_node)
    graph.add_node("retrieval",   retrieval_node)
    graph.add_node("summarise",   summary_node)
    graph.add_node("synthesise",  synthesis_node)
    graph.set_entry_point("coordinator")
    graph.add_edge("coordinator", "retrieval")
    graph.add_edge("retrieval",   "summarise")
    graph.add_edge("summarise",   "synthesise")
    graph.add_edge("synthesise",  END)
    return graph.compile()