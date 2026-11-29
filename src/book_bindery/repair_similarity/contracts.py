from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class FollowUp:
    repair_id: str
    technique: str
    observed: datetime
    recurrence: bool
    window_days: int
    verified: bool

    @classmethod
    def parse(cls, row):
        if not isinstance(row, dict):
            raise ValueError("业务单据必须为 JSON 对象")
        return cls(
            validate_repair_id(row.get("repair_id")),
            validate_technique(row.get("technique")),
            validate_observed(row.get("observed")),
            validate_recurrence(row.get("recurrence")),
            validate_window_days(row.get("window_days")),
            validate_verified(row.get("verified")),
        )


def validate_repair_id(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("回访对应返修案例缺失或取值无效")
    return value.strip()


def validate_technique(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("回访工艺缺失或取值无效")
    return value.strip()


def validate_observed(value):
    try:
        value = datetime.fromisoformat(value)
    except (TypeError, ValueError) as error:
        raise ValueError("返修回访登记日不是有效日期格式") from error
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValueError("返修回访登记日缺失或取值无效")
    return value


def validate_recurrence(value):
    if type(value) is not bool:
        raise ValueError("是否再次开胶缺失或取值无效")
    return value


def validate_window_days(value):
    if type(value) is not int or value <= 0:
        raise ValueError("回访观察天数缺失或取值无效")
    return value


def validate_verified(value):
    if type(value) is not bool:
        raise ValueError("回访是否核实缺失或取值无效")
    return value
