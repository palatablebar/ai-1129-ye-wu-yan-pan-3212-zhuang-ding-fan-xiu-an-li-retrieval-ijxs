from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class GlueProcess:
    technique: str
    materials: tuple[str, ...]
    binding: tuple[str, ...]
    min_pull: float
    max_pull: float
    coated_ok: bool
    equipment: tuple[str, ...]
    approval: str

    @classmethod
    def parse(cls, row):
        if not isinstance(row, dict):
            raise ValueError("业务单据必须为 JSON 对象")
        return cls(
            validate_technique(row.get("technique")),
            validate_materials(row.get("materials")),
            validate_binding(row.get("binding")),
            validate_min_pull(row.get("min_pull")),
            validate_max_pull(row.get("max_pull")),
            validate_coated_ok(row.get("coated_ok")),
            validate_equipment(row.get("equipment")),
            validate_approval(row.get("approval")),
        )


def validate_technique(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("返修工艺缺失或取值无效")
    return value.strip()


def validate_materials(value):
    if not isinstance(value, list) or any(not isinstance(term, str) or not term.strip() for term in value):
        raise ValueError("可用纸材缺失或取值无效")
    return tuple(dict.fromkeys(tag.strip() for tag in value))


def validate_binding(value):
    if not isinstance(value, list) or any(not isinstance(term, str) or not term.strip() for term in value):
        raise ValueError("可用装订方式缺失或取值无效")
    return tuple(dict.fromkeys(tag.strip() for tag in value))


def validate_min_pull(value):
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError("最低拉页力度缺失或取值无效")
    return float(value)


def validate_max_pull(value):
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError("最高拉页力度缺失或取值无效")
    return float(value)


def validate_coated_ok(value):
    if type(value) is not bool:
        raise ValueError("可处理涂布纸缺失或取值无效")
    return value


def validate_equipment(value):
    if not isinstance(value, list) or any(not isinstance(term, str) or not term.strip() for term in value):
        raise ValueError("必须具备的设备缺失或取值无效")
    return tuple(dict.fromkeys(tag.strip() for tag in value))


def validate_approval(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("工艺核验记录缺失或取值无效")
    return value.strip()
