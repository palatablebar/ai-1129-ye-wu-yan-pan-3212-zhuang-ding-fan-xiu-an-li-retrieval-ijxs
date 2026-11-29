from dataclasses import dataclass
from datetime import datetime
from math import isfinite


@dataclass(frozen=True)
class DefectTicket:
    ticket: str
    known_at: datetime
    paper_type: str
    paper_lot: str
    binding: str
    coated: bool
    pull_n: float
    zones: tuple[str, ...]

    @classmethod
    def parse(cls, row):
        if not isinstance(row, dict):
            raise ValueError("业务单据必须为 JSON 对象")
        return cls(
            validate_ticket(row.get("ticket")),
            validate_known_at(row.get("known_at")),
            validate_paper_type(row.get("paper_type")),
            validate_paper_lot(row.get("paper_lot")),
            validate_binding(row.get("binding")),
            validate_coated(row.get("coated")),
            validate_pull_n(row.get("pull_n")),
            validate_zones(row.get("zones")),
        )


def validate_ticket(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("装订返修单号缺失或取值无效")
    return value.strip()


def validate_known_at(value):
    try:
        value = datetime.fromisoformat(value)
    except (TypeError, ValueError) as error:
        raise ValueError("质量复核时点不是有效日期格式") from error
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("质量复核时点缺失或取值无效")
    return value


def validate_paper_type(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("书芯介质缺失或取值无效")
    return value.strip()


def validate_paper_lot(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("纸张批次缺失或取值无效")
    return value.strip()


def validate_binding(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("装订方式缺失或取值无效")
    return value.strip()


def validate_coated(value):
    if type(value) is not bool:
        raise ValueError("书芯表面是否涂布缺失或取值无效")
    return value


def validate_pull_n(value):
    if type(value) not in (int, float) or not isfinite(value) or value < 0:
        raise ValueError("拉页力度缺失或取值无效")
    return float(value)


def validate_zones(value):
    if not isinstance(value, list) or any(not isinstance(term, str) or not term.strip() for term in value):
        raise ValueError("开胶部位缺失或取值无效")
    return tuple(dict.fromkeys(tag.strip() for tag in value))
