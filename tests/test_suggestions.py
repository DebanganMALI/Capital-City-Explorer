import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from src.utils import suggest_countries, find_best_country_match


def test_suggest_fallback(monkeypatch):
    monkeypatch.setattr(
        "src.utils.build_country_index",
        lambda: [
            ("United States", "u1"),
            ("United Kingdom", "u2"),
            ("Côte d'Ivoire", "u3"),
        ],
    )
    # simulate no rapidfuzz
    monkeypatch.setattr("src.utils.process", None)
    monkeypatch.setattr("src.utils.fuzz", None)
    res = suggest_countries("United", limit=5)
    assert "United States" in res
    assert "United Kingdom" in res


def test_find_best_match_alias(monkeypatch):
    monkeypatch.setattr(
        "src.utils.build_country_index",
        lambda: [("United States", "u1"), ("Côte d'Ivoire", "u3")],
    )
    assert find_best_country_match("usa") == "United States"
    assert find_best_country_match("ivory coast") in ("Côte d'Ivoire", "Côte d'Ivoire")
