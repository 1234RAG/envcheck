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


def test_empty_files_edge_case(tmp_path: Path, capsys):
    example = tmp_path / ".env.example"
    env = tmp_path / ".env"
    example.write_text("# Only comments here\n\n", encoding="utf-8")
    env.write_text("", encoding="utf-8")

    code = main(["--env", str(env), "--example", str(example)])
    out = capsys.readouterr().out

    assert code == 0
    assert "OK: .env matches .env.example" in out


def test_missing_file_bad_input(capsys):
    code = main(["--env", "missing.env", "--example", "missing.example"])
    err = capsys.readouterr().err

    assert code == 2
    assert "Error: File not found" in err


def test_malformed_line_bad_input(tmp_path: Path):
    bad_env = tmp_path / "bad.env"
    bad_env.write_text("VALID_KEY=123\nINVALID_LINE_WITHOUT_EQUALS\n", encoding="utf-8")

    with pytest.raises(ValueError, match="Invalid syntax"):
        parse_env_file(str(bad_env))
