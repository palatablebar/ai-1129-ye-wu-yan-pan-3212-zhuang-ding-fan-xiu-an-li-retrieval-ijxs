from .freeze import evaluate


def run(case: dict, prior: dict) -> dict:
    if "spine_symptoms" not in prior:
        raise ValueError("缺少前置结果 spine_symptoms")
    return evaluate(case, prior["spine_symptoms"])
