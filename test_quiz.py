#!/usr/bin/env python3
"""Unit tests for the Quiz App (Day 6). Run with: python -m unittest test_quiz -v"""

import unittest

from quiz import (
    QUESTIONS,
    check_answer,
    categories,
    filter_questions,
    grade,
    run_quiz,
    score_quiz,
    select_questions,
    validate_question,
)

SAMPLE = {
    "question": "What is 2 + 2?",
    "options": ["3", "4", "5", "6"],
    "answer": 1,
    "category": "general",
    "topic": "Maths",
}


def make_inputs(answers):
    """Build a fake input() that returns each answer in turn."""
    answers = iter(answers)

    def fake_input(_prompt=""):
        return next(answers)

    return fake_input


class TestValidateQuestion(unittest.TestCase):
    def test_valid_question(self):
        self.assertTrue(validate_question(SAMPLE))

    def test_all_bank_questions_valid(self):
        for q in QUESTIONS:
            with self.subTest(question=q["question"]):
                self.assertTrue(validate_question(q))

    def test_bank_has_ten_questions(self):
        self.assertEqual(len(QUESTIONS), 10)

    def test_rejects_wrong_option_count(self):
        bad = dict(SAMPLE, options=["a", "b"])
        self.assertFalse(validate_question(bad))

    def test_rejects_out_of_range_answer(self):
        self.assertFalse(validate_question(dict(SAMPLE, answer=4)))
        self.assertFalse(validate_question(dict(SAMPLE, answer=-1)))

    def test_rejects_non_dict(self):
        self.assertFalse(validate_question("not a dict"))

    def test_rejects_empty_question_text(self):
        self.assertFalse(validate_question(dict(SAMPLE, question="")))


class TestCheckAnswer(unittest.TestCase):
    def test_correct_index(self):
        self.assertTrue(check_answer(SAMPLE, 1))

    def test_wrong_index(self):
        self.assertFalse(check_answer(SAMPLE, 0))

    def test_correct_letter(self):
        self.assertTrue(check_answer(SAMPLE, "B"))
        self.assertTrue(check_answer(SAMPLE, "b"))  # lowercase works

    def test_wrong_letter(self):
        self.assertFalse(check_answer(SAMPLE, "A"))

    def test_invalid_inputs_are_wrong_not_errors(self):
        for bad in (4, -1, "E", "", "BB", None, 1.5, True):
            with self.subTest(bad=bad):
                self.assertFalse(check_answer(SAMPLE, bad))


class TestFilteringAndSelection(unittest.TestCase):
    def test_filter_by_category(self):
        python_qs = filter_questions(QUESTIONS, "python")
        self.assertEqual(len(python_qs), 5)
        self.assertTrue(all(q["category"] == "python" for q in python_qs))

    def test_filter_case_insensitive(self):
        self.assertEqual(len(filter_questions(QUESTIONS, "PYTHON")), 5)

    def test_filter_unknown_category_empty(self):
        self.assertEqual(filter_questions(QUESTIONS, "history"), [])

    def test_filter_none_returns_all(self):
        self.assertEqual(len(filter_questions(QUESTIONS, None)), 10)

    def test_categories(self):
        self.assertEqual(categories(QUESTIONS), ["general", "python"])

    def test_select_num_limits_count(self):
        self.assertEqual(len(select_questions(QUESTIONS, num=3, shuffle=False)), 3)

    def test_select_num_bigger_than_pool_returns_all(self):
        self.assertEqual(len(select_questions(QUESTIONS, num=99, shuffle=False)), 10)

    def test_select_invalid_num_returns_all(self):
        self.assertEqual(len(select_questions(QUESTIONS, num=0, shuffle=False)), 10)
        self.assertEqual(len(select_questions(QUESTIONS, num=-2, shuffle=False)), 10)

    def test_seeded_shuffle_is_reproducible(self):
        first = select_questions(QUESTIONS, seed=42)
        second = select_questions(QUESTIONS, seed=42)
        self.assertEqual(
            [q["question"] for q in first], [q["question"] for q in second]
        )

    def test_no_shuffle_keeps_file_order(self):
        selected = select_questions(QUESTIONS, shuffle=False)
        self.assertEqual(selected[0]["question"], QUESTIONS[0]["question"])


class TestScoring(unittest.TestCase):
    def test_perfect_score(self):
        score, total = score_quiz([SAMPLE, SAMPLE], [1, "B"])
        self.assertEqual((score, total), (2, 2))

    def test_partial_score(self):
        score, total = score_quiz([SAMPLE, SAMPLE], [1, 0])
        self.assertEqual((score, total), (1, 2))

    def test_missing_answers_count_as_wrong(self):
        score, total = score_quiz([SAMPLE, SAMPLE], [1])
        self.assertEqual((score, total), (1, 2))

    def test_extra_answers_ignored(self):
        score, total = score_quiz([SAMPLE], [1, 1, 1])
        self.assertEqual((score, total), (1, 1))

    def test_grade_messages(self):
        self.assertIn("Perfect", grade(5, 5))
        self.assertIn("Great", grade(4, 5))
        self.assertIn("Good effort", grade(3, 5))
        self.assertIn("Keep practising", grade(1, 5))
        self.assertEqual(grade(0, 0), "No questions asked.")


class TestInteractiveRun(unittest.TestCase):
    def test_full_run_scores_correctly(self):
        qs = [SAMPLE, SAMPLE]
        score, total, quit_early = run_quiz(
            qs, input_fn=make_inputs(["B", "A"]), print_fn=lambda *a: None
        )
        self.assertEqual((score, total, quit_early), (1, 2, False))

    def test_quit_early(self):
        score, total, quit_early = run_quiz(
            [SAMPLE, SAMPLE], input_fn=make_inputs(["Q"]), print_fn=lambda *a: None
        )
        self.assertTrue(quit_early)
        self.assertEqual(total, 0)

    def test_invalid_input_then_valid(self):
        score, total, quit_early = run_quiz(
            [SAMPLE],
            input_fn=make_inputs(["maybe", "B"]),
            print_fn=lambda *a: None,
        )
        self.assertEqual((score, total), (1, 1))


if __name__ == "__main__":
    unittest.main()
