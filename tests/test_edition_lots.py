from copy import deepcopy
from pathlib import Path
import json

import pytest

from book_bindery.edition_lots import run


def scenario(name="normal"):
    cases_path = Path(__file__).resolve().parents[1] / "sample_data" / "cases.json"
    return json.loads(cases_path.read_text(encoding="utf-8"))[name]

from catalog_fixtures import through


# TRAP-42

def test_future_repair_document_cannot_leak_into_archive():
    sample = scenario()
    assert [row["revision"] for row in through(sample, "edition_lots")["documents"] if row["id"]=="B-17"]==[2]


# TRAP-25

def test_conflicting_latest_repair_is_quarantined():
    sample = scenario()
    sample["repairs"].append(sample["repairs"][0] | {"technique":"冲突工艺"})
    assert any(x["status"]=="DIVERGENT_REPAIR_REPORT" for x in through(sample, "edition_lots")["rejects"])


def test_normal_case_uses_only_applied_techniques():
    sample = scenario()
    assert all(row["applied"] for row in through(sample, "edition_lots")["documents"])


def test_missing_case_id_does_not_break_other_records():
    sample = scenario()
    sample["repairs"].append({"title":"单据缺页"})
    result=through(sample, "edition_lots")
    assert result["documents"] and result["rejects"][0]["status"]=="BAD_REPAIR_REPORT"
