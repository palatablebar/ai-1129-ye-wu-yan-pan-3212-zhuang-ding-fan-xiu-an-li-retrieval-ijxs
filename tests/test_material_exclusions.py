from copy import deepcopy
from pathlib import Path
import json

import pytest

from book_bindery.material_exclusions import run


def scenario(name="normal"):
    cases_path = Path(__file__).resolve().parents[1] / "sample_data" / "cases.json"
    return json.loads(cases_path.read_text(encoding="utf-8"))[name]

from catalog_fixtures import through


def test_coated_stock_explicitly_blocks_hot_glue():
    sample = scenario()
    out=through(sample, "material_exclusions")
    assert any(row["id"]=="B-62" and "COATING_BLOCKS_GLUE" in row["reasons"] for row in out["rejects"])


def test_missing_guillotine_declines_rupture_repair():
    sample = scenario()
    sample["plant_tools"].remove("切纸刀")
    assert any("EQUIPMENT_MISSING" in row["reasons"] for row in through(sample, "material_exclusions")["rejects"])


def test_exact_lower_pull_limit_passes():
    sample = scenario()
    sample["defect"]["pull_n"]=10
    assert any(row["id"]=="B-17" for row in through(sample, "material_exclusions")["admitted"])


def test_ungoverned_procedure_cannot_be_recommended():
    sample = scenario()
    sample["procedures"].pop(0)
    assert any(row["reasons"]==["PROCESS_UNAPPROVED"] for row in through(sample, "material_exclusions")["rejects"])
