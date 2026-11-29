from dataclasses import dataclass


@dataclass(frozen=True)
class DefectDocument:
    id: str
    title: str
    observation: str
    zones: tuple[str, ...]
    lot: str
    paper: str
    technique: str

    @classmethod
    def parse(cls, row):
        if not isinstance(row, dict):
            raise ValueError("业务单据必须为 JSON 对象")
        return cls(
            validate_id(row.get("id")),
            validate_title(row.get("title")),
            validate_observation(row.get("observation")),
            validate_zones(row.get("zones")),
            validate_lot(row.get("lot")),
            validate_paper(row.get("paper")),
            validate_technique(row.get("technique")),
        )


def validate_id(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("返修证据编号缺失或取值无效")
    return value.strip()


def validate_title(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("证据标题缺失或取值无效")
    return value.strip()


def validate_observation(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("故障实录缺失或取值无效")
    return value.strip()


def validate_zones(value):
    if not isinstance(value, list) or any(not isinstance(term, str) or not term.strip() for term in value):
        raise ValueError("记录缺陷部位缺失或取值无效")
    return tuple(dict.fromkeys(tag.strip() for tag in value))


def validate_lot(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("纸材批号缺失或取值无效")
    return value.strip()


def validate_paper(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("纸材类型缺失或取值无效")
    return value.strip()


def validate_technique(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("建议工艺缺失或取值无效")
    return value.strip()
