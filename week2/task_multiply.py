"""Candidate task: multi-digit multiplication.

    generate(level, n, seed=0) -> list of {"question": str, "answer": int}
    reward(problem, completion) -> 1.0 if the number in the last <answer> tags is the product, else 0.0

Difficulty knob: level 1 = 2-digit x 2-digit, level 2 = 3-digit x 3-digit, ...
"""
import random
import re

def generate(level, n, seed=0):
    rng = random.Random(f"mul-{level}-{seed}")
    digits = level + 1  # level 1 = 2-digit numbers, level 2 = 3-digit, ...
    lo, hi = 10 ** (digits - 1), 10 ** digits - 1
    problems = []
    for _ in range(n):
        a, b = rng.randint(lo, hi), rng.randint(lo, hi)
        problems.append({"question": f"What is {a} * {b}?", "answer": a * b})
    return problems

def extract_answer(completion):
    """The text inside the last <answer>...</answer>, or None."""
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None

def reward(problem, completion):
    answer = extract_answer(completion)
    if answer is None:
        return 0.0
    try:
        return 1.0 if int(answer.replace(",", "")) == problem["answer"] else 0.0
    except ValueError:
        return 0.0
