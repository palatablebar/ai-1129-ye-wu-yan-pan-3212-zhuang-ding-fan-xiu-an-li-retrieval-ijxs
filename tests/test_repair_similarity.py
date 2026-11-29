from copy import deepcopy
from pathlib import Path
import json

import pytest

from book_bindery.repair_similarity import run


def scenario(name="normal"):
    cases_path = Path(__file__).resolve().parents[1] / "sample_data" / "cases.json"
    return json.loads(cases_path.read_text(encoding="utf-8"))[name]

from catalog_fixtures import through


# TRAP-50

def test_text_score_scaling_does_not_change_evidence_order():
    sample = scenario()
    from book_bindery.repair_similarity.ranking import ranks
    rows=through(sample, "repair_similarity")["ranked"]
    assert ranks(rows)==ranks([x | {"lexical":10000*x["lexical"]} for x in rows])


def test_future_return_not_counted_in_risk():
    sample = scenario()
    out=through(sample, "repair_similarity")
    assert out["risk_cohorts"]["PUR 二次开槽"]==2


# TRAP-43

def test_posterior_when_no_follow_up_is_defined():
    sample = scenario()
    sample["followups"]=[]
    assert all(row["recurrence_risk"]==0.25 for row in through(sample, "repair_similarity")["ranked"])


def test_conflicting_follow_up_is_contained():
    sample = scenario()
    probe=sample["followups"][0]
    sample["followups"].append(probe | {"recurrence":not probe["recurrence"]})
    assert through(sample, "repair_similarity")["risk_cohorts"]["PUR 二次开槽"]==1
