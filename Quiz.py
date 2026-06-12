# Quiz.py
# A simple quiz program that asks the user three general knowledge questions

def ask_question(question, correct_answer):
    """
    Displays a question, accepts user input,
    and returns 1 if the answer is correct,
    otherwise returns 0.
    """
    user_answer = input(question + "\nYour Answer: ").strip().lower()

    if user_answer == correct_answer.lower():
        print(" Correct Answer!\n")
        return 1
    else:
        print(f" Incorrect. The correct answer is {correct_answer}.\n")
        return 0


def main():
    print("=" * 50)
    print("      WELCOME TO THE GENERAL KNOWLEDGE QUIZ ON BASIC PYTHON PROGRAMMING")
    print("=" * 50)

    score = 0

    # Quiz Questions
    score += ask_question(
        "1. Who invented python programming language?",
        "Guido van Rossum"
    )

    score += ask_question(
        "2. What function is used to display output in Python?",
        "print()"
    )

    score += ask_question(
        "3. IS & ISNOT belong to which type of operator?",
        "Identity Operator"
    )
    score += ask_question(
        "4. Which function is used to take input from the user in Python?",
        "input()"
    )
    score += ask_question(
        "5. How do you create a comment in Python?",
        "#"
    )

    # Final Result
    print("=" * 50)
    print("               QUIZ COMPLETED")
    print("=" * 50)
    print(f"Final Score: {score}/3")

    percentage = (score / 3) * 100
    print(f"Percentage: {percentage:.2f}%")

    if score == 3:
        print(" Outstanding Performance!")
    elif score == 2:
        print(" Good Job! Keep Learning.")
    elif score == 1:
        print(" Nice Attempt. Practice More.")
    else:
        print(" Keep Studying and Try Again!")

    print("=" * 50)


# Program Entry Point
if __name__ == "__main__":
    main()