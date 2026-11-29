from copy import deepcopy
from pathlib import Path
import json

import pytest

from book_bindery.bindery_record import run


def scenario(name="normal"):
    cases_path = Path(__file__).resolve().parents[1] / "sample_data" / "cases.json"
    return json.loads(cases_path.read_text(encoding="utf-8"))[name]

from catalog_fixtures import through


def test_citations_match_returned_original_text():
    sample = scenario()
    result=through(sample, "bindery_record")
    assert len(result["results"])>=2
    for row in result["results"]:
        for citation in row["citations"]:
            assert row["observed_detail"][citation["start"]:citation["end"]]==citation["excerpt"]


# TRAP-53

def test_case_batch_invariance():
    sample = scenario()
    expected=through(sample, "bindery_record")
    through(scenario("edge"),"bindery_record")
    assert through(sample, "bindery_record")==expected


def test_incompatible_paper_escalates_without_candidates():
    sample = scenario()
    sample=scenario("empty")
    result=through(sample, "bindery_record")
    assert result["results"]==[] and result["summary"]["status"]=="PAUSE_AND_ESCALATE"


def test_limit_does_not_erase_admission_count():
    sample = scenario()
    sample["limit"]=1
    result=through(sample, "bindery_record")
    assert len(result["results"])==1 and result["summary"]["candidates_admitted"]>=2
