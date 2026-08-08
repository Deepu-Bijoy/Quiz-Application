import csv

class Quiz:
    def __init__(self):
        self.questions = [
            {
                "question": "Which language is used for AI and Machine Learning?",
                "options": ("A. Python", "B. HTML", "C. CSS", "D. SQL"),
                "answer": "A"
            },
            {
                "question": "Which keyword is used to create a class in Python?",
                "options": ("A. function", "B. class", "C. object", "D. define"),
                "answer": "B"
            },
            {
                "question": "Which data type stores key-value pairs?",
                "options": ("A. List", "B. Tuple", "C. Set", "D. Dictionary"),
                "answer": "D"
            },
            {
                "question": "Which symbol is used for comments in Python?",
                "options": ("A. //", "B. /* */", "C. #", "D. --"),
                "answer": "C"
            },
            {
                "question": "Which keyword is used to handle exceptions?",
                "options": ("A. error", "B. try", "C. check", "D. exception"),
                "answer": "B"
            }
        ]

        self.score = 0

    def start_quiz(self):
        self.score = 0

        print("\n===== Python Quiz =====")

        for number, question in enumerate(self.questions, 1):
            print(f"\nQuestion {number}: {question['question']}")

            for option in question["options"]:
                print(option)

            while True:
                answer = input("Enter your answer (A/B/C/D): ").upper()

                if answer in {"A", "B", "C", "D"}:
                    break

                print("Invalid answer! Please enter A, B, C, or D.")

            if answer == question["answer"]:
                print("Correct!")
                self.score += 1
            else:
                print(f"Wrong! Correct answer: {question['answer']}")

        self.show_result()

    def show_result(self):
        total = len(self.questions)

        print("\n===== Quiz Result =====")
        print(f"Score: {self.score}/{total}")

        percentage = (self.score / total) * 100
        print(f"Percentage: {percentage:.2f}%")

        if percentage >= 80:
            print("Excellent! 🎉")
        elif percentage >= 50:
            print("Good job! 👍")
        else:
            print("Keep practicing! 📚")

        self.save_result()

    def save_result(self):
        try:
            with open("quiz_results.txt", "a") as file:
                file.write(f"Score: {self.score}/{len(self.questions)}\n")
        except Exception as error:
            print("Could not save result:", error)


def main():
    quiz = Quiz()

    while True:
        print("\n===== MENU =====")
        print("1. Start Quiz")
        print("2. View Quiz Information")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            quiz.start_quiz()

        elif choice == "2":
            print("\nThis quiz contains 5 Python programming questions.")
            print("Your score will be saved in quiz_results.txt.")

        elif choice == "3":
            print("Thank you for playing!")
            break

        else:
            print("Invalid choice! Please try again.")


main()
