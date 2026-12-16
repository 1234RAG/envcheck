from pathlib import Path
import pytest
from envcheck import format_report, main, parse_env_file, validate_env


def test_valid_env_matches_template(tmp_path: Path, capsys):
    example = tmp_path / ".env.example"
    env = tmp_path / ".env"
    example.write_text("PORT=8000\nHOST=localhost\n", encoding="utf-8")
    env.write_text("PORT=9000\nHOST=127.0.0.1\n", encoding="utf-8")

    code = main(["--env", str(env), "--example", str(example)])
    out = capsys.readouterr().out

    assert code == 0
    assert "OK: .env matches .env.example" in out


def test_detects_missing_empty_and_extra_keys():
    template = {"PORT": "8000", "API_KEY": "secret", "DB_URL": "pg://"}
    actual = {"PORT": "8000", "API_KEY": "", "CUSTOM_FLAG": "1"}

    report = validate_env(actual, template)

    assert report == {
        "missing": ["DB_URL"],
        "empty": ["API_KEY"],
        "extra": ["CUSTOM_FLAG"],
    }


def test_strict_mode_fails_on_extra_keys():
    report = {"missing": [], "empty": [], "extra": ["DEBUG"]}
    text, is_valid = format_report(report, strict=True)

    assert is_valid is False
    assert "Validation FAILED:" in text
    assert "EXTRA   (1): DEBUG" in text
