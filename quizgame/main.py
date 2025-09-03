from data import question_data
from question_model import Question
from quiz_brain import QuizBrain

question_bank = []

# Create a list of Question objects from the data
for question in question_data:
    question_text = question["text"]
    question_answer = question["answer"]
    new_question = Question(question_text, question_answer)
    question_bank.append(new_question)

# Start the quiz
quiz = QuizBrain(question_bank)

while quiz.still_have_questions():
    quiz.next_question()

# Final message
print("You've completed the quiz")
print(f"Your final score was: {quiz.score}/{quiz.question_number}")