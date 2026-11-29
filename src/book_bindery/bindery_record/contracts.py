from dataclasses import dataclass
from math import isfinite


@dataclass(frozen=True)
class RepairSuggestion:
    id: str
    title: str
    procedure: str
    score: float
    recurrence_risk: float
    terms: list
    zone_matches: tuple[str, ...]
    approval: str

    @classmethod
    def parse(cls, row):
        if not isinstance(row, dict):
            raise ValueError("业务单据必须为 JSON 对象")
        return cls(
            validate_id(row.get("id")),
            validate_title(row.get("title")),
            validate_procedure(row.get("procedure")),
            validate_score(row.get("score")),
            validate_recurrence_risk(row.get("recurrence_risk")),
            validate_terms(row.get("terms")),
            validate_zone_matches(row.get("zone_matches")),
            validate_approval(row.get("approval")),
        )


def validate_id(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("工艺参考单号缺失或取值无效")
    return value.strip()


def validate_title(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("返修参考名称缺失或取值无效")
    return value.strip()


def validate_procedure(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("对应返修工艺缺失或取值无效")
    return value.strip()


def validate_score(value):
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError("候选融合分缺失或取值无效")
    return float(value)


def validate_recurrence_risk(value):
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError("再开胶后验概率缺失或取值无效")
    return float(value)


def validate_terms(value):
    if not isinstance(value, list):
        raise ValueError("原文匹配证据缺失或取值无效")
    return list(value)


def validate_zone_matches(value):
    if not isinstance(value, list) or any(not isinstance(term, str) or not term.strip() for term in value):
        raise ValueError("重合缺陷部位缺失或取值无效")
    return tuple(dict.fromkeys(tag.strip() for tag in value))


def validate_approval(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("工艺许可单号缺失或取值无效")
    return value.strip()
