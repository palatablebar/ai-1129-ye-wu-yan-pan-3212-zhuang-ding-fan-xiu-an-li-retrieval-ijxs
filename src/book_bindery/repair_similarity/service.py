from .ranking import evaluate


def run(case: dict, prior: dict) -> dict:
    if "spine_symptoms" not in prior:
        raise ValueError("缺少前置结果 spine_symptoms")
    if "material_exclusions" not in prior:
        raise ValueError("缺少前置结果 material_exclusions")
    return evaluate(case, prior["spine_symptoms"], prior["material_exclusions"])
