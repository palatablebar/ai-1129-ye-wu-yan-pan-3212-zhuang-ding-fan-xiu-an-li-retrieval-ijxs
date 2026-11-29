from copy import deepcopy
from pathlib import Path
import json

import pytest

from book_bindery.spine_symptoms import run


def scenario(name="normal"):
    cases_path = Path(__file__).resolve().parents[1] / "sample_data" / "cases.json"
    return json.loads(cases_path.read_text(encoding="utf-8"))[name]

from catalog_fixtures import through


def test_duplicate_defect_zones_collapse():
    sample = scenario()
    sample["defect"]["zones"]=["书脊","书脊"]
    assert through(sample, "spine_symptoms")["zones"]==["书脊"]


def test_explicit_lot_casing_normalized():
    sample = scenario()
    sample["defect"]["paper_lot"]=" ＬＯＴ－８ "
    assert through(sample, "spine_symptoms")["paper_lot"]=="lot-8"


def test_no_observed_zone_is_rejected():
    sample = scenario()
    sample["defect"]["zones"]=[]
    with pytest.raises(ValueError, match="开胶部位"):
        through(sample, "spine_symptoms")


def test_search_captures_chinese_bigrams():
    sample = scenario()
    sample["query"]="胶口扯页"
    assert "胶口" in through(sample, "spine_symptoms")["tokens"]
