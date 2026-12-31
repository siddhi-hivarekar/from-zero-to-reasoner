"""Candidate task: Countdown.

    generate(level, n, seed=0) -> list of {"question": str, "answer": int, "numbers": list}
    reward(problem, completion) -> 1.0 if the expression in the last <answer> tags uses each
                                   given number exactly once and equals the target, else 0.0

Difficulty knob: level 1 = 3 numbers, level 2 = 4 numbers, ...
"""
import random
import re

def generate(level, n, seed=0):
    rng = random.Random(f"countdown-{level}-{seed}")
    count = level + 2  # level 1 = 3 numbers, level 2 = 4 numbers, ...
    problems = []
    while len(problems) < n:
        numbers = [rng.randint(1, 10) for _ in range(count)]
        target = numbers[0]
        for x in numbers[1:]:
            op = rng.choice("+-*")
            target = target + x if op == "+" else target - x if op == "-" else target * x
        if target <= 0:
            continue
        shown = numbers[:]
        rng.shuffle(shown)
        question = (f"Using the numbers {shown}, each exactly once, and the operations "
                    f"+, -, *, / and parentheses, write an expression that equals {target}.")
        problems.append({"question": question, "answer": target, "numbers": numbers})
    return problems

def extract_answer(completion):
    """The text inside the last <answer>...</answer>, or None."""
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None

def reward(problem, completion):
    expr = extract_answer(completion)
    if expr is None:
        return 0.0
    expr = expr.split("=")[0]  # allow "3 * 4 + 2 = 14"
    if not re.fullmatch(r"[\d\s+\-*/()]+", expr):
        return 0.0
    used = sorted(int(x) for x in re.findall(r"\d+", expr))
    if used != sorted(problem["numbers"]):
        return 0.0
    try:
        value = eval(expr, {"__builtins__": {}})
    except Exception:
        return 0.0
    return 1.0 if abs(value - problem["answer"]) < 1e-6 else 0.0
