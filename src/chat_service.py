from .IntentClassifier import classify, Intent
from .agent import agent
from .tools import (
    knowledge_base_search,
    refresh_knowledge_base,
)


def process_message(user_id: str, question: str) -> str:
    """
    Main entry point for all chat requests.
    """

    intent = classify(question)

    if intent == Intent.GENERAL:

        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": question
                    }
                ]
            },
        config={
        "configurable": {
            "thread_id": user_id
        }
    }

        )

        return result["messages"][-1].content

    elif intent == Intent.DOCUMENT:

        return knowledge_base_search.invoke(
            {"query": question}
        )

    elif intent == Intent.ADMIN:

        return refresh_knowledge_base.invoke({})