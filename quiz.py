#!/usr/bin/env python3
"""Quiz App — Day 6 of the Daily AI & CS Mini Projects series.

A beginner-friendly multiple-choice quiz in pure Python (standard
library only). Questions live in plain dictionaries, so adding your own
questions is just adding another dict — no database, no setup.

Run it:

    python quiz.py                    # all 10 questions, shuffled
    python quiz.py --category python  # only Python questions
    python quiz.py --num 5            # only 5 questions
    python quiz.py --no-shuffle       # questions in file order

Each question is a dict with these keys:

    question : str            -- the question text
    options  : list[str]      -- exactly 4 answer choices
    answer   : int            -- index (0-3) of the correct option
    category : str            -- e.g. "python" or "general"
    topic    : str            -- short topic label, shown in results
"""

import argparse
import random
import sys

# ---------------------------------------------------------------------------
# Question bank
# ---------------------------------------------------------------------------

QUESTIONS = [
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "def", "define", "function"],
        "answer": 1,
        "category": "python",
        "topic": "Functions",
    },
    {
        "question": "What does the len() function return for the string 'hello'?",
        "options": ["4", "5", "6", "hello"],
        "answer": 1,
        "category": "python",
        "topic": "Built-ins",
    },
    {
        "question": "Which data structure in Python stores key-value pairs?",
        "options": ["list", "tuple", "set", "dict"],
        "answer": 3,
        "category": "python",
        "topic": "Data structures",
    },
    {
        "question": "What is the result of 7 // 2 in Python?",
        "options": ["3.5", "3", "2", "4"],
        "answer": 1,
        "category": "python",
        "topic": "Operators",
    },
    {
        "question": "Which of these is NOT a valid Python variable name?",
        "options": ["my_var", "_count", "2fast", "total2"],
        "answer": 2,
        "category": "python",
        "topic": "Syntax",
    },
    {
        "question": "What does CPU stand for?",
        "options": [
            "Central Processing Unit",
            "Computer Personal Unit",
            "Central Program Utility",
            "Core Processing Utility",
        ],
        "answer": 0,
        "category": "general",
        "topic": "Hardware",
    },
    {
        "question": "Which of these is a loop in programming?",
        "options": ["if", "for", "else", "return"],
        "answer": 1,
        "category": "general",
        "topic": "Control flow",
    },
    {
        "question": "What does HTML stand for?",
        "options": [
            "Hyper Text Markup Language",
            "High Tech Machine Language",
            "Hyperlink Text Mode Language",
            "Home Tool Markup Language",
        ],
        "answer": 0,
        "category": "general",
        "topic": "Web basics",
    },
    {
        "question": "Which data structure works on a first-in, first-out (FIFO) basis?",
        "options": ["Stack", "Queue", "Tree", "Graph"],
        "answer": 1,
        "category": "general",
        "topic": "Data structures",
    },
    {
        "question": "In binary, what is 1 + 1?",
        "options": ["2", "10", "11", "1"],
        "answer": 1,
        "category": "general",
        "topic": "Binary",
    },
]

LETTERS = "ABCD"


# ---------------------------------------------------------------------------
# Core logic (pure functions — easy to test without any input/output)
# ---------------------------------------------------------------------------

def validate_question(question):
    """Return True if a question dict is well formed, else False."""
    if not isinstance(question, dict):
        return False
    if not isinstance(question.get("question"), str) or not question["question"]:
        return False
    options = question.get("options")
    if not isinstance(options, list) or len(options) != 4:
        return False
    if any(not isinstance(o, str) or not o for o in options):
        return False
    answer = question.get("answer")
    if not isinstance(answer, int) or isinstance(answer, bool):
        return False
    if not 0 <= answer < 4:
        return False
    return True


def check_answer(question, choice):
    """Return True if `choice` (0-3, or a letter 'A'-'D') is correct.

    Anything else — out-of-range numbers, unknown letters, wrong types —
    is simply wrong, never an exception.
    """
    if isinstance(choice, str):
        choice = choice.strip().upper()
        if len(choice) != 1 or choice not in LETTERS:
            return False
        choice = LETTERS.index(choice)
    if not isinstance(choice, int) or isinstance(choice, bool):
        return False
    if not 0 <= choice < 4:
        return False
    return choice == question["answer"]


def filter_questions(questions, category=None):
    """Return the questions in `category`, or all of them if None."""
    if category is None:
        return list(questions)
    wanted = category.strip().lower()
    return [q for q in questions if q["category"].lower() == wanted]


def select_questions(questions, num=None, shuffle=True, seed=None):
    """Pick up to `num` questions, shuffled unless shuffle is False.

    `seed` makes the shuffle reproducible — handy for tests and for
    replaying the same quiz. Invalid `num` values (<= 0, non-int) mean
    "take all questions" rather than crashing.
    """
    pool = list(questions)
    if shuffle:
        rng = random.Random(seed)
        rng.shuffle(pool)
    if isinstance(num, int) and not isinstance(num, bool) and num > 0:
        pool = pool[:num]
    return pool


def score_quiz(questions, answers):
    """Score a list of answers against `questions`.

    `answers` is a list of choices (ints or letters), one per question.
    Missing answers count as wrong; extra answers are ignored.
    Returns (score, total).
    """
    score = 0
    for question, answer in zip(questions, answers):
        if check_answer(question, answer):
            score += 1
    return score, len(questions)


def grade(score, total):
    """Return a short message for a score out of `total`."""
    if total == 0:
        return "No questions asked."
    pct = score / total
    if pct == 1.0:
        return "Perfect score! Outstanding!"
    if pct >= 0.8:
        return "Great job!"
    if pct >= 0.5:
        return "Good effort — keep practising!"
    return "Keep practising — try again!"


def categories(questions):
    """Return the sorted, unique categories in a question list."""
    return sorted({q["category"] for q in questions})


# ---------------------------------------------------------------------------
# Interactive quiz
# ---------------------------------------------------------------------------

def ask_question(question, number, total, input_fn=input, print_fn=print):
    """Ask one question, return True if the user answered correctly."""
    print_fn(f"\nQ{number}/{total}: {question['question']}")
    for letter, option in zip(LETTERS, question["options"]):
        print_fn(f"  {letter}. {option}")
    while True:
        raw = input_fn("Your answer (A-D, or Q to quit): ").strip().upper()
        if raw == "Q":
            return None  # user quit
        if len(raw) == 1 and raw in LETTERS:
            break
        print_fn("Please type a single letter A, B, C or D (or Q to quit).")
    correct = check_answer(question, raw)
    if correct:
        print_fn("Correct!")
    else:
        right = question["options"][question["answer"]]
        print_fn(f"Not quite — the answer was {LETTERS[question['answer']]}. {right}")
    return correct


def run_quiz(questions, input_fn=input, print_fn=print):
    """Run the interactive quiz. Returns (score, total, quit_early)."""
    score = 0
    answered = 0
    for i, question in enumerate(questions, start=1):
        result = ask_question(question, i, len(questions), input_fn, print_fn)
        if result is None:
            return score, answered, True
        answered += 1
        if result:
            score += 1
    return score, len(questions), False


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="A multiple-choice quiz app (pure Python, no setup)."
    )
    parser.add_argument(
        "--category", default=None,
        help="Only ask questions from this category "
             f"(available: {', '.join(categories(QUESTIONS))}).",
    )
    parser.add_argument(
        "--num", type=int, default=None,
        help="How many questions to ask (default: all).",
    )
    parser.add_argument(
        "--no-shuffle", action="store_true",
        help="Ask questions in file order instead of shuffling.",
    )
    parser.add_argument(
        "--seed", type=int, default=None,
        help="Seed for the shuffle, so the same quiz can be replayed.",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)
    pool = filter_questions(QUESTIONS, args.category)
    if args.category is not None and not pool:
        print(f"No questions found in category '{args.category}'.")
        print(f"Available categories: {', '.join(categories(QUESTIONS))}")
        return 1
    selected = select_questions(
        pool, num=args.num, shuffle=not args.no_shuffle, seed=args.seed
    )
    if not selected:
        print("No questions to ask.")
        return 1
    print(f"Quiz time! {len(selected)} question(s). Answer with A, B, C or D.")
    score, total, quit_early = run_quiz(selected)
    if quit_early:
        print(f"\nYou quit early. Score so far: {score}/{total}.")
    else:
        print(f"\nFinal score: {score}/{total} — {grade(score, total)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
