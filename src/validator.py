class InputValidator:

    @staticmethod
    def validate(question: str) -> str:
        if question is None:
            raise ValueError("Question cannot be None.")

        question = question.strip()

        if not question:
            raise ValueError("Question cannot be empty.")

        if len(question) > 5000:
            raise ValueError("Question is too long.")

        return question