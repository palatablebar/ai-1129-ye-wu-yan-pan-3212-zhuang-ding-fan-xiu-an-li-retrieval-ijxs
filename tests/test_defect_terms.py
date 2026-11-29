from copy import deepcopy
from pathlib import Path
import json

import pytest

from book_bindery.defect_terms import run


def scenario(name="normal"):
    cases_path = Path(__file__).resolve().parents[1] / "sample_data" / "cases.json"
    return json.loads(cases_path.read_text(encoding="utf-8"))[name]

from catalog_fixtures import through


# TRAP-45

def test_compatibility_expansion_keeps_original_span():
    sample = scenario()
    from book_bindery.defect_terms.index import citation
    value="📕Ａß书脊“渗胶”"
    match=citation("ass书",value)
    assert match["excerpt"]=="Ａß书" and value[match["start"]:match["end"]]==match["excerpt"]


def test_named_symptom_expands_operator_alias():
    sample = scenario()
    sample["query"]="扯页"
    assert "拉页" in through(sample, "defect_terms")["terms"]


def test_unrelated_query_drops_candidate_even_if_same_lot():
    sample = scenario()
    sample["query"]="机场摆渡"
    assert through(sample, "defect_terms")["candidates"]==[]


def test_same_zone_ratio_is_bounded():
    sample = scenario()
    assert all(0<=row["zone_fraction"]<=1 for row in through(sample, "defect_terms")["candidates"])


def test_combining_mark_is_preserved_in_evidence_excerpt():
    from book_bindery.defect_terms.index import citation

    source="A cafe\u0301 书脊开胶"
    hit=citation("café",source)
    assert hit["excerpt"]=="cafe\u0301"
    assert source[hit["start"]:hit["end"]]==hit["excerpt"]
