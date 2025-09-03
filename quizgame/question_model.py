class Question:
    """
    Represents a single quiz question.

    Attributes:
        text (str): The text of the question.
        answer (str): The correct answer ("True" or "False").
    """

    def __init__(self, q_text, q_answer):
        self.text = q_text
        self.answer = q_answer
