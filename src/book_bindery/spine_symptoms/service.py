from .symptoms import evaluate


def run(case: dict, prior: dict) -> dict:
    return evaluate(case)
