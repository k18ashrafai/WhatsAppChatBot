from langchain_core.tools import tool
from .index_manager import load_or_create_index, rebuild_index

index = load_or_create_index()
query_engine = index.as_query_engine(similarity_top_k=3) if index else None

@tool
def knowledge_base_search(query: str) -> str:
    '''Search internal premium documents.'''
    global query_engine

    if query_engine is None:
        return "Knowledge base is empty."

    return str(query_engine.query(query))

@tool
def refresh_knowledge_base(dummy: str = "") -> str:
    '''Rebuild the document index.'''
    global index, query_engine

    index = rebuild_index()

    if index is None:
        query_engine = None
        return "No documents found."

    query_engine = index.as_query_engine(similarity_top_k=3)
    return "Knowledge base refreshed successfully."
