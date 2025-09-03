# TrueFalseQuizOOP

This is an educational project built for learning and practicing Object-Oriented Programming (OOP) in Python. The program runs a True/False quiz in the console, where users answer trivia questions, receive instant feedback, and track their score throughout the session.

## Installation guide

This project runs entirely on Python’s standard library and requires no external packages.

1. Make sure you have Python 3.6 or higher installed.
2. Clone the repository: `git clone https://github.com/your-username/TrueFalseQuizOOP.git`
3. Open a terminal and navigate to the project directory.
4. Run the script: `python main.py`

## Usage guide

Once the script is started, the program will display a series of True/False questions, like:

`Q.1: A slug's blood is green. (True/False):`

You can type your answer directly into the console (`True` or `False`). After each question:

- You will be told whether your answer was correct.
- Your current score will be displayed.
- The quiz will proceed to the next question automatically.

After all questions have been answered, the final result will be shown, e.g.:

`You've completed the quiz.`  
`Your final score was: 10/12`

### Features

- 12 built-in trivia questions.
- Score tracking with immediate feedback.
- Modular structure using OOP principles.
- Easily extendable with new questions or external data sources.

## File structure

| File              | Description                                         |
|-------------------|-----------------------------------------------------|
| `main.py`         | Entry point of the program; handles flow of quiz    |
| `data.py`         | Contains the list of quiz questions and answers     |
| `question_model.py` | Defines the `Question` class for data modeling     |
| `quiz_brain.py`   | Contains the quiz logic and scoring functionality   |

## License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.
