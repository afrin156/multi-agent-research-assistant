from typing import TypedDict, List

class ResearchState(TypedDict):
    query: str
    sub_queries: List[str]
    retrieved_chunks: List[str]
    summaries: List[str]
    final_answer: str
    sources: List[str]