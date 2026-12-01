from pathlib import Path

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
