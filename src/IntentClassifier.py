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


PROMPT = """
You are an intent classifier.

Your job is ONLY to classify the user's request.

Return ONLY one word.

GENERAL
Questions about public knowledge.

Examples:
- Capital of France
- Explain Python
- What is AI?
- Explain Java 21

DOCUMENT
Questions that require searching the indexed LIC documents.

Examples:
- Jeevan Labh
- Eligibility
- Claim process
- Surrender value
- Loan facility
- Maturity benefit
- Riders
- Policy brochure
- FAQ

ADMIN
Administrative operations.

Examples:
- Refresh documents
- Reload documents
- Rebuild index
- Update knowledge base

Question:
{question}

Return ONLY

GENERAL
DOCUMENT
ADMIN
"""


def classify(question: str) -> Intent:

    response = router_llm.invoke(
        PROMPT.format(question=question)
    )

    intent = response.content.strip().upper()

    try:
        return Intent(intent)

    except ValueError:

        return Intent.GENERAL