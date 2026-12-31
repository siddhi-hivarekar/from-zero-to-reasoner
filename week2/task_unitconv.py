"""Candidate task: unit-conversion word problems.

    generate(level, n, seed=0) -> list of {"question": str, "answer": int}
    reward(problem, completion) -> 1.0 if the number in the last <answer> tags is right, else 0.0

Difficulty knob:
    level 1 = one conversion, e.g. "3 hours and 25 minutes" -> minutes
    level 2 = two conversions in a row, e.g. "2 days and 5 hours" -> minutes
"""
import random
import re

ONE_STEP = [  # (big unit, small unit, small units per big unit)
    ("kilometres", "metres", 1000),
    ("metres", "centimetres", 100),
    ("kilograms", "grams", 1000),
    ("litres", "millilitres", 1000),
    ("hours", "minutes", 60),
    ("minutes", "seconds", 60),
    ("days", "hours", 24),
]
TWO_STEP = [  # (big, middle, small, middle per big, small per middle)
    ("days", "hours", "minutes", 24, 60),
    ("hours", "minutes", "seconds", 60, 60),
    ("kilometres", "metres", "centimetres", 1000, 100),
]

def generate(level, n, seed=0):
    rng = random.Random(f"unitconv-{level}-{seed}")
    problems = []
    for _ in range(n):
        if level == 1:
            big, small, f = rng.choice(ONE_STEP)
            a, b = rng.randint(2, 20), rng.randint(1, f - 1)
            question = f"How many {small} are there in {a} {big} and {b} {small}?"
            answer = a * f + b
        else:
            big, mid, small, f1, f2 = rng.choice(TWO_STEP)
            a, b = rng.randint(2, 9), rng.randint(1, f1 - 1)
            question = f"How many {small} are there in {a} {big} and {b} {mid}?"
            answer = (a * f1 + b) * f2
        problems.append({"question": question, "answer": answer})
    return problems

def extract_answer(completion):
    """The text inside the last <answer>...</answer>, or None."""
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None

def reward(problem, completion):
    answer = extract_answer(completion)
    if answer is None:
        return 0.0
    # accept "205" or "205 minutes": a number, optionally followed by a unit word
    match = re.fullmatch(r"(-?[\d,]+)\s*[A-Za-z ]*", answer)
    if match is None:
        return 0.0
    try:
        return 1.0 if int(match.group(1).replace(",", "")) == problem["answer"] else 0.0
    except ValueError:
        return 0.0
