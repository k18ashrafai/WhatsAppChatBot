from enum import Enum

from langchain_openai import ChatOpenAI

from .config import OPENAI_API_KEY


class Intent(Enum):
    GENERAL = "GENERAL"
    DOCUMENT = "DOCUMENT"
    ADMIN = "ADMIN"


router_llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key=OPENAI_API_KEY,
    temperature=0
)


def classify(question: str) -> Intent:
    """
    Determine which processing path the user's
    question should follow.
    """

    prompt = f"""
You are an intent classifier.

Classify the user's question into ONE category.

GENERAL
Examples:
- Capital of France
- Explain Java 21
- What is AI?
- Difference between REST and GraphQL

DOCUMENT
Examples:
- Leave policy
- Premium amount
- Policy number
- Invoice
- Employee handbook
- LIC receipt
- Renewal premium
- Company report
- CGST amount
- SGST amount
- Internal document

ADMIN
Examples:
- Refresh documents
- Reload documents
- Rebuild index
- Update knowledge base

Question:
{question}

Return ONLY one word:

GENERAL
DOCUMENT
ADMIN
"""

    response = router_llm.invoke(prompt)

    return Intent(response.content.strip())