# Quiz App — Day 6

A beginner-friendly multiple-choice quiz app in pure Python — no
third-party packages, no setup. Answer questions, get instant feedback,
and see your final score at the end.

## Features

- 10 built-in questions across two categories: **python** (5) and **general** (5)
- Instant feedback after every answer, with the correct answer shown when you miss one
- Filter by category, limit the number of questions, or replay the same quiz with a seed
- Quit anytime with `Q` — your score so far is kept
- Safe input handling: invalid letters are re-asked, never a crash

## How to run

Requires Python 3.8+ — no third-party packages needed.

```bash
python quiz.py
```

```
Quiz time! 10 question(s). Answer with A, B, C or D.

Q1/10: Which keyword is used to define a function in Python?
  A. func
  B. def
  C. define
  D. function
Your answer (A-D, or Q to quit): B
Correct!
...
Final score: 8/10 — Great job!
```

**Useful options:**

```bash
python quiz.py --category python   # only Python questions
python quiz.py --num 5             # only 5 questions
python quiz.py --no-shuffle        # questions in file order
python quiz.py --seed 42           # same shuffled order every time
```

## Run the tests

```bash
python -m unittest test_quiz -v
```

## Add your own questions

Questions are plain dictionaries in `quiz.py` — just append one to `QUESTIONS`:

```python
{
    "question": "What is the capital of France?",
    "options": ["London", "Berlin", "Paris", "Madrid"],
    "answer": 2,          # index of the correct option (0-3)
    "category": "general",
    "topic": "Geography",
},
```

## What you learn

- **Dictionaries as data** — questions, options and answers as structured data
- **Scoring and branching** — grading logic and feedback messages
- **Input validation** — accepting only A–D, handling bad input gracefully
- **Filtering and shuffling** — categories, `random.Random` with a seed
- **Unit testing** — testing logic without real user input (fake `input()` functions)
- **CLI design** — `argparse` options for category, count, shuffle and seed

## Project structure

```
quiz.py        # the app (question bank + scoring + CLI)
test_quiz.py   # 30 unit tests
.gitignore     # keeps Python cache files out of the repo
```

Part of the [Daily AI & CS Mini Projects](https://github.com/imran-shar) series — Day 6 of 30, beginner level.
