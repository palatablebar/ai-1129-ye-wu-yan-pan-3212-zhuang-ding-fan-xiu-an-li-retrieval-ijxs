from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class RepairEntry:
    id: str
    title: str
    completed: datetime
    recorded: datetime
    revision: int
    lot: str
    technique: str
    applied: bool

    @classmethod
    def parse(cls, row):
        if not isinstance(row, dict):
            raise ValueError("业务单据必须为 JSON 对象")
        return cls(
            validate_id(row.get("id")),
            validate_title(row.get("title")),
            validate_completed(row.get("completed")),
            validate_recorded(row.get("recorded")),
            validate_revision(row.get("revision")),
            validate_lot(row.get("lot")),
            validate_technique(row.get("technique")),
            validate_applied(row.get("applied")),
        )


def validate_id(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("历史工单号缺失或取值无效")
    return value.strip()


def validate_title(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("生产案例名称缺失或取值无效")
    return value.strip()


def validate_completed(value):
    try:
        value = datetime.fromisoformat(value)
    except (TypeError, ValueError) as error:
        raise ValueError("返修验收时间不是有效日期格式") from error
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("返修验收时间缺失或取值无效")
    return value


def validate_recorded(value):
    try:
        value = datetime.fromisoformat(value)
    except (TypeError, ValueError) as error:
        raise ValueError("台账登记时间不是有效日期格式") from error
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("台账登记时间缺失或取值无效")
    return value


def validate_revision(value):
    if type(value) is not int or value <= 0:
        raise ValueError("工单版次缺失或取值无效")
    return value


def validate_lot(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("历史纸料批号缺失或取值无效")
    return value.strip()


def validate_technique(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("返修工艺缺失或取值无效")
    return value.strip()


def validate_applied(value):
    if type(value) is not bool:
        raise ValueError("工艺是否执行缺失或取值无效")
    return value
