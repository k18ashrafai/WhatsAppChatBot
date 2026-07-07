from pathlib import Path

from charset_normalizer.cli import query_yes_no
from langchain.tools import tool
from langchain_openai import ChatOpenAI

from llama_index.core.postprocessor import LLMRerank
from llama_index.llms.openai import OpenAI

from .config import OPENAI_API_KEY

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0
)

reranker = LLMRerank(
    top_n=3,
    llm=OpenAI(
        model="gpt-4o-mini",
        api_key=OPENAI_API_KEY,
        temperature=0,
    ),
)

from .index_manager import (
    load_or_create_index,
    rebuild_index,
)

# --------------------------------------------------
# Load Index
# --------------------------------------------------

index = load_or_create_index()



# --------------------------------------------------
# Knowledge Base Search
# --------------------------------------------------

@tool
def knowledge_base_search(query: str) -> str:
    """
    Search the LIC Knowledge Base.

    Use this tool ONLY for:

    - LIC Product Brochures
    - Policy Features
    - Benefits
    - Eligibility
    - Claim Process
    - FAQ
    - Loan
    - Riders
    - Maturity
    - Surrender Value
    """

    if index is None:
        return "Knowledge Base is empty."

    # ------------------------------------------
    # Retrieve Top-10 Chunks
    # ------------------------------------------

    retriever = index.as_retriever(
        similarity_top_k=10
    )

    nodes = retriever.retrieve(query)

    if not nodes:
        return (
            "I couldn't find this information "
            "in the indexed LIC documents."
        )

    # ------------------------------------------
    # Rerank to Top-3
    # ------------------------------------------

    nodes = reranker.postprocess_nodes(
        nodes,
        query_str=query
    )

    # ------------------------------------------
    # Query Engine
    # ------------------------------------------

    query_engine = index.as_query_engine(
        similarity_top_k=10,
        node_postprocessors=[reranker],
        response_mode="compact"
    )

    prompt = f"""
You are an LIC Insurance Assistant.

Answer ONLY from the indexed documents.

Rules:

1. Never guess.

2. Never use outside knowledge.

3. If the answer is unavailable, say:

"I couldn't find this information in the uploaded LIC documents."

Question:

{query}
"""

    response = query_engine.query(prompt)

    # ------------------------------------------
    # Sources
    # ------------------------------------------

    sources = []

    for node in nodes:

        source = Path(
            node.metadata.get(
                "source",
                "Unknown"
            )
        ).stem

        if source not in sources:
            sources.append(source)

    source_text = ", ".join(sources)

    return (
        f"{response}\n\n"
        f"Sources: {source_text}"
    )

# --------------------------------------------------
# Refresh Knowledge Base
# --------------------------------------------------

@tool
def refresh_knowledge_base() -> str:
    """
    Rebuild the Knowledge Base.
    """

    global index

    index = rebuild_index()

    return "Knowledge Base refreshed successfully."

@tool
def compare_policies(query: str) -> str:
    """
    Compare multiple LIC policies.
    """

    query_engine = index.as_query_engine(
        similarity_top_k=10
    )
    print(query)
    response = query_engine.query(
        f"""
Compare the policies using ONLY the indexed documents.


OUTPUT FORMAT REQUIREMENT:
- You are strictly FORBIDDEN from using long text paragraphs to show the comparison features.
- You MUST present the final comparison using a clean Markdown Table.
- The table must contain policy name as columns.
- If data for a specific feature is completely missing for a policy in your documents, write 'Data Not Available' in that cell.

Question:

{query}
"""
    )

    return str(response)