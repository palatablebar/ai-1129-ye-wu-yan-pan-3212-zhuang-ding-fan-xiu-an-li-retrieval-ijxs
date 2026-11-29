from .recording import evaluate


def run(case: dict, prior: dict) -> dict:
    if "spine_symptoms" not in prior:
        raise ValueError("缺少前置结果 spine_symptoms")
    if "edition_lots" not in prior:
        raise ValueError("缺少前置结果 edition_lots")
    if "defect_terms" not in prior:
        raise ValueError("缺少前置结果 defect_terms")
    if "material_exclusions" not in prior:
        raise ValueError("缺少前置结果 material_exclusions")
    if "repair_similarity" not in prior:
        raise ValueError("缺少前置结果 repair_similarity")
    return evaluate(case, prior["spine_symptoms"], prior["edition_lots"], prior["defect_terms"], prior["material_exclusions"], prior["repair_similarity"])
