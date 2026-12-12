from collections import Counter
from pathlib import Path
import sys
import pytest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
sys.path.insert(0, str(ROOT / "src"))
from utils import generate_mst_session, load_lure_bins, summarize_test


def test_session():
    s, t = generate_mst_session(asset_dir=ASSETS / "objects", bin_file=ASSETS / "set1_bins.tsv",
                                seed=78078, items_per_test_condition=64, test_keys=("x", "y", "z"))
    assert len(s) == 128 and len(t) == 192
    assert [r.to_dict()["pair_id"] for r in s[:5]] == [135, 33, 28, 15, 185]
    assert [r.to_dict()["pair_id"] for r in t[:5]] == [190, 167, 24, 98, 88]
    studied = {r.to_dict()["pair_id"] for r in s}
    assert len(studied) == 128
    assert len({r.to_dict()["pair_id"] for r in t}) == 192
    assert sorted(Counter(r.to_dict()["lure_bin"] for r in t if r == "lure").values()) == [12, 13, 13, 13, 13]
    for row in t:
        data = row.to_dict()
        assert (data["pair_id"] in studied) == (row != "foil")
        assert data["image_member"] == ("b" if row == "lure" else "a")
        assert data["correct_key"] == {"target": "x", "lure": "y", "foil": "z"}[row]
        with Image.open(data["image_path"]) as photo:
            w, h = data["image_size"]
            assert w / h == pytest.approx(photo.width / photo.height)
            assert max(w, h) == pytest.approx(10)


def test_scoring():
    rows = [dict(phase="test", condition=condition, response_key=key, correct=correct)
            for condition, key, correct in [("target", "x", True), ("lure", "y", True),
                                            ("foil", "y", False), ("foil", "", None)]]
    result = summarize_test(rows, test_keys=("x", "y", "z"))
    assert result == dict(ldi=.5, recognition=1., accuracy=.5, response_rate=.75, mean_rt=None)


def test_bad_bins(tmp_path):
    bins = tmp_path / "bins.tsv"
    bins.write_text((ASSETS / "set1_bins.tsv").read_text() + "\n1\t2")
    with pytest.raises(ValueError, match="Duplicate"):
        load_lure_bins(bins)
