class QuizBrain:
    """
    Controls the quiz logic.

    Attributes:
        question_number (int): Tracks the current question number.
        question_list (list): List of quiz questions and answers.
        score (int): Tracks score.
    """

    def __init__(self, q_list):
        """
        Initializes the quiz engine.

        Args:
            q_list (list): A list of Question objects.
        """
        self.question_number = 0
        self.question_list = q_list
        self.score = 0

    def still_have_questions(self):
        """
        Checks if there are more questions left.

        Returns:
            bool: True if more questions are available, False otherwise.
        """
        return len(self.question_list) > self.question_number

    def next_question(self):
        """
        Displays the next question, takes user input,
        and checks the answer.
        """
        current_question = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"Q.{self.question_number}: {current_question.text} (True/False)?: ")
        self.check_answer(user_answer, current_question.answer)

    def check_answer(self, user_answer, correct_answer):
        """
        Compares the user's answer with the correct answer
        and updates the score accordingly.

        Args:
            user_answer (str): The user's input.
            correct_answer (str): The correct answer ("True"/"False").
        """
        if user_answer.lower() == correct_answer.lower():
            print("You got it right!")
            self.score += 1
        else:
            print("That's wrong")
        print(f"The correct answer was: {correct_answer}.")
        print(f"Your current score is: {self.score}/{self.question_number}")
        print("\n")
