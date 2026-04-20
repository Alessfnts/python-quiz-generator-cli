"""
Context:
CLI quiz generator that loads questions from a JSON file,
randomizes them, interacts with the user, and saves scores.

Features:
- Load questions from JSON
- Random quiz generation
- Interactive CLI gameplay
- Score tracking with timestamp
"""

import json
import random
from datetime import datetime


# --- Data loading ---
def load_questions(file_path):
    """Load questions from a JSON file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            questions = json.load(f)
            print(f"Loaded {len(questions)} questions.")
            return questions
    except FileNotFoundError:
        print(f"Error: file '{file_path}' not found.")
    except json.JSONDecodeError:
        print("Error: invalid JSON format.")
    return None


# --- Quiz generation ---
def generate_quiz(questions, n):
    """Select n random questions."""
    n = min(n, len(questions))
    return random.sample(questions, n)


# --- Quiz execution ---
def run_quiz(quiz, username):
    """Run the quiz and return the score."""
    score = 0
    total = len(quiz)

    print("\n" + "=" * 50)
    print(f"Welcome {username}! Quiz start: {total} questions")
    print("=" * 50)

    for i, q in enumerate(quiz):
        print(f"\n--- Question {i + 1}/{total} ---")
        print(q["question"])

        shuffled_choices = random.sample(q["choices"], len(q["choices"]))

        for idx, choice in enumerate(shuffled_choices):
            print(f"{idx + 1}. {choice}")

        while True:
            user_input = input("Answer (number or 'q' to quit): ").lower()

            if user_input == "q":
                print("\nQuiz stopped.")
                return score, total

            try:
                index = int(user_input) - 1
                if 0 <= index < len(shuffled_choices):
                    selected = shuffled_choices[index]
                    break
                else:
                    print("Invalid number.")
            except ValueError:
                print("Invalid input.")

        if selected == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong. Correct answer: {q['answer']}")

    return score, total


# --- Score saving ---
def save_score(username, score, total):
    """Append score to a text file with timestamp."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] | User: {username} | Score: {score}/{total}\n"

    try:
        with open("scores.txt", "a", encoding="utf-8") as f:
            f.write(line)
        print("\nScore saved.")
    except Exception as e:
        print(f"Error writing score: {e}")


# --- Main program ---
def main():
    print("--- Quiz Generator ---")

    username = input("Enter your name: ").strip() or "Anonymous"

    questions = load_questions("questions.json")
    if not questions:
        return

    while True:
        try:
            max_q = len(questions)
            n = int(input(f"Number of questions (1-{max_q}): "))
            if 1 <= n <= max_q:
                break
            print("Invalid range.")
        except ValueError:
            print("Enter a valid number.")

    quiz = generate_quiz(questions, n)
    score, total = run_quiz(quiz, username)

    print("\n" + "=" * 50)
    print(f"Quiz finished. Score: {score}/{total}")
    print("=" * 50)

    save_score(username, score, total)


if __name__ == "__main__":
    main()