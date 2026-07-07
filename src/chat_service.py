from .validator import InputValidator
from .IntentClassifier import classify, Intent
from .agent import agent
from .tools import (
    knowledge_base_search,
    refresh_knowledge_base, compare_policies,
)
from .logger import logger

# Short-term memory
conversation_memory = {}

def process_message(
        user_id: str,
        question: str
):

    # ----------------------------
    # Input Validation
    # ----------------------------

    question = InputValidator.validate(
        question
    )

    logger.info(
        "User=%s Question=%s",
        user_id,
        question
    )

    # ----------------------------
    # Conversation Memory
    # ----------------------------

    history = conversation_memory.get(
        user_id,
        []
    )

    # ----------------------------
    # Intent Classification
    # ----------------------------

    intent = classify(question)

    print(intent)

    logger.info(
        "Intent=%s",
        intent.value
    )

    # ----------------------------
    # GENERAL
    # ----------------------------

    if intent == Intent.GENERAL:

        result = agent.invoke(

            {
                "messages": history + [

                    {
                        "role": "user",
                        "content": question
                    }

                ]

            }

        )

        answer = result["messages"][-1].content

    # ----------------------------
    # DOCUMENT
    # ----------------------------

    elif intent == Intent.DOCUMENT:

        answer = knowledge_base_search.invoke(

            {
                "query": question
            }

        )

    elif intent == Intent.COMPARE:

        answer = compare_policies.invoke(
            {
                "query": question
            }
        )

    # ----------------------------
    # ADMIN
    # ----------------------------

    elif intent == Intent.ADMIN:

        answer = refresh_knowledge_base.invoke({})

    # ----------------------------
    # Save Memory
    # ----------------------------

    history.append(

        {
            "role": "user",
            "content": question
        }

    )

    history.append(

        {
            "role": "assistant",
            "content": answer
        }

    )

    conversation_memory[user_id] = history[-10:]

    logger.info(
        "Completed Request"
    )

    return answer