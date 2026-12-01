from pathlib import Path
from types import SimpleNamespace

import pandas as pd

import yaml

from scripts.validate_symbols import configured_symbols


def test_configured_symbols_collect_nested_and_deduplicate(tmp_path: Path):
    config = {
        "market": {
            "core": [{"yahoo_symbol": "ABC.DE"}, {"yahoo_symbol": "XYZ.AS"}],
            "themes": [{"yahoo_symbol_candidate": "ABC.DE"}],
        }
    }
    path = tmp_path / "settings.yaml"
    path.write_text(yaml.safe_dump(config), encoding="utf-8")

    assert configured_symbols(path) == ["ABC.DE", "XYZ.AS"]


def test_configured_symbols_ignores_blank_and_non_string_values(tmp_path: Path):
    path = tmp_path / "settings.yaml"
    path.write_text(
        "market:\n  items:\n    - yahoo_symbol: ''\n    - yahoo_symbol: 123\n",
        encoding="utf-8",
    )

    assert configured_symbols(path) == []


def test_validate_symbol_counts_only_positive_close_values(monkeypatch):
    from scripts import validate_symbols

    class FakeTicker:
        fast_info = {"currency": "EUR"}

        def history(self, **kwargs):
            return pd.DataFrame(
                {"Close": [100.0, 0.0, -2.0, float("nan")], "Volume": [10, 20, 30, 40]},
                index=pd.date_range("2026-01-01", periods=4, freq="D"),
            )

    monkeypatch.setitem(__import__("sys").modules, "yfinance", SimpleNamespace(Ticker=lambda symbol: FakeTicker()))
    row = validate_symbols.validate_symbol("TEST.DE")

    assert row["status"] == "OK"
    assert row["rows"] == 4
    assert row["valid_close_rows"] == 1
