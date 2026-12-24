"""Offline tests for scripts/render_readme.py. No network call, per ADR 0001/0002."""

from __future__ import annotations

import dataclasses
import json
import subprocess
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

import pytest

from scripts import render_readme as rr

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures"


def real_config() -> list[rr.ProjectConfig]:
    return rr.load_config(ROOT / "projects.toml")


def real_template() -> str:
    return (ROOT / "README.template.md").read_text(encoding="utf-8")


def config_with_number_changed(number_id: str, **changes: Any) -> list[rr.ProjectConfig]:
    """The real config, with one number entry changed."""
    out = []
    for project in real_config():
        numbers = tuple(
            dataclasses.replace(n, **changes) if n.id == number_id else n for n in project.numbers
        )
        out.append(dataclasses.replace(project, numbers=numbers))
    return out


# --- format_number -----------------------------------------------------------------


@pytest.mark.parametrize(
    ("value", "decimals", "percent", "thousands", "expected"),
    [
        (Decimal("0.7687397655034531"), 3, False, False, "0.769"),
        (Decimal("0.7524034704425905"), 3, False, False, "0.752"),
        (Decimal("12"), 0, False, False, "12"),
        (Decimal("0.4589"), 0, True, False, "46%"),
        (Decimal("61502"), 0, False, True, "61,502"),
        (Decimal("-1.005"), 2, False, False, "-1.01"),
    ],
)
def test_format_number(
    value: Decimal, decimals: int, percent: bool, thousands: bool, expected: str
) -> None:
    config = rr.NumberConfig(
        id="x", path="x", row="x", decimals=decimals, percent=percent, thousands=thousands
    )
    assert rr.format_number(value, config) == expected


# --- source_matches ------------------------------------------------------------------


def test_source_matches_no_key() -> None:
    # By the time source_matches() runs, parse_claims_table() has already stripped
    # the backticks off the Source cell (see ClaimRow construction).
    assert rr.source_matches(
        "reports/metrics.json", "reports/metrics.json", "models.lightgbm.roc_auc"
    )


def test_source_matches_with_key_prefix() -> None:
    assert rr.source_matches(
        "reports/metrics.json#n_questions.verified", "reports/metrics.json", "n_questions.verified"
    )


def test_source_matches_wrong_file() -> None:
    assert not rr.source_matches("other/file.json", "reports/metrics.json", "a.b")


def test_source_matches_key_not_prefix() -> None:
    assert not rr.source_matches("reports/metrics.json#other.key", "reports/metrics.json", "a.b")


# --- value_cell_matches ---------------------------------------------------------------


def test_value_cell_matches_plain_number() -> None:
    config = rr.NumberConfig(id="x", path="x", row="x", decimals=0, percent=False, thousands=False)
    assert rr.value_cell_matches("12", "12", config)


def test_value_cell_matches_among_several_numbers() -> None:
    config = rr.NumberConfig(id="x", path="x", row="x", decimals=3, percent=False, thousands=False)
    value_cell = (
        "0.752 (0.745-0.759); 0.227 (0.216-0.238); 0.769 (0.762-0.775); 0.254 (0.242-0.265)"
    )
    assert rr.value_cell_matches(value_cell, "0.769", config)
    assert rr.value_cell_matches(value_cell, "0.752", config)


def test_value_cell_matches_missing_number() -> None:
    config = rr.NumberConfig(id="x", path="x", row="x", decimals=3, percent=False, thousands=False)
    assert not rr.value_cell_matches("0.500 (0.400-0.600)", "0.769", config)


def test_value_cell_matches_percent_form() -> None:
    config = rr.NumberConfig(id="x", path="x", row="x", decimals=0, percent=True, thousands=False)
    assert rr.value_cell_matches("58%", "58%", config)


def test_value_cell_matches_both_ends_of_a_hyphen_range() -> None:
    """A range such as 0.762-0.775 holds 0.762 and 0.775, as tools/claims_check.py reads it."""
    config = rr.NumberConfig(id="x", path="x", row="x", decimals=3, percent=False, thousands=False)
    assert rr.value_cell_matches("0.769 (0.762-0.775)", "0.762", config)
    assert rr.value_cell_matches("0.769 (0.762-0.775)", "0.775", config)
    assert not rr.value_cell_matches("0.769 (0.762-0.775)", "-0.775", config)


def test_value_cell_matches_a_real_negative_number() -> None:
    config = rr.NumberConfig(id="x", path="x", row="x", decimals=2, percent=False, thousands=False)
    assert rr.value_cell_matches("3; -0.20; 9", "-0.20", config)
    assert not rr.value_cell_matches("3; -0.20; 9", "0.20", config)


def test_value_cell_matches_a_number_with_a_thousands_comma() -> None:
    config = rr.NumberConfig(id="x", path="x", row="x", decimals=0, percent=False, thousands=True)
    assert rr.value_cell_matches("2,100; 350; 0", "2,100", config)
    assert not rr.value_cell_matches("2,100; 350; 0", "100", config)


# --- json_value ------------------------------------------------------------------------


def test_json_value_nested_path() -> None:
    data = {"a": {"b": {"c": 0.5}}}
    assert rr.json_value(data, "a.b.c") == Decimal("0.5")


def test_json_value_missing_path() -> None:
    with pytest.raises(rr.RenderError):
        rr.json_value({"a": 1}, "a.b")


def test_json_value_not_a_number() -> None:
    with pytest.raises(rr.RenderError):
        rr.json_value({"a": "text"}, "a")


def test_json_value_rejects_bool() -> None:
    with pytest.raises(rr.RenderError):
        rr.json_value({"a": True}, "a")


# --- parse_claims_table ------------------------------------------------------------------


def test_parse_claims_table_reads_rows() -> None:
    text = (
        "# Claims\n\n"
        "| Claim | Value | Source | Command |\n"
        "|---|---|---|---|\n"
        "| Hand-checked questions | 12"
        " | `reports/metrics.json#n_questions.verified` | `make eval` |\n"
    )
    rows = rr.parse_claims_table(text)
    assert len(rows) == 1
    assert rows[0].claim == "Hand-checked questions"
    assert rows[0].value == "12"
    assert rows[0].source == "reports/metrics.json#n_questions.verified"


def test_parse_claims_table_ignores_non_claims_tables() -> None:
    text = "| A | B |\n|---|---|\n| 1 | 2 |\n"
    assert rr.parse_claims_table(text) == []


def test_parse_claims_table_on_real_fixtures() -> None:
    for repo in (
        "retail-demand-forecast",
        "credit-risk-scorecard",
        "bank-filings-rag",
        "second-look",
        "nyc-rideshare-congestion",
        "bank-var-backtest",
        "household-credit-stress",
        "pillar3-pd-backtest",
        "loan-vintage-monitor",
    ):
        text = (FIXTURES / repo / "CLAIMS.md").read_text(encoding="utf-8")
        rows = rr.parse_claims_table(text)
        assert rows, f"{repo}: expected at least one claim row"


# --- OfflineFetcher ------------------------------------------------------------------------


def test_offline_fetcher_reads_recorded_commits() -> None:
    fetcher = rr.OfflineFetcher(FIXTURES)
    assert fetcher.commit("credit-risk-scorecard") == "b7b7493bdfaea08c9b93da70cbd1a3aa37f5c0b2"
    assert fetcher.commit("bank-filings-rag") == "0ed6c60b1ae90eec73b660c3116e2da48e80e913"


def test_offline_fetcher_unknown_repo() -> None:
    fetcher = rr.OfflineFetcher(FIXTURES)
    with pytest.raises(rr.RenderError):
        fetcher.commit("not-a-real-repo")


def test_offline_fetcher_reads_files() -> None:
    fetcher = rr.OfflineFetcher(FIXTURES)
    commit = fetcher.commit("credit-risk-scorecard")
    text = fetcher.read("credit-risk-scorecard", commit, "reports/metrics.json")
    assert json.loads(text)["models"]["lightgbm"]["roc_auc"]


def test_offline_fetcher_missing_file(tmp_path: Path) -> None:
    (tmp_path / "SOURCES.md").write_text("- `repo` at `abc1234`\n", encoding="utf-8")
    fetcher = rr.OfflineFetcher(tmp_path)
    with pytest.raises(rr.RenderError):
        fetcher.read("repo", "abc1234", "reports/metrics.json")


# --- render: end to end on the real files ------------------------------------------------


def test_render_matches_committed_readme() -> None:
    rendered, sources = rr.render(real_template(), real_config(), rr.OfflineFetcher(FIXTURES))
    committed = (ROOT / "README.md").read_text(encoding="utf-8")
    assert rendered == committed
    assert sources == {
        "retail-demand-forecast": "0df952bac97b9dabebbd88b5c7e396bcc0d34abc",
        "credit-risk-scorecard": "b7b7493bdfaea08c9b93da70cbd1a3aa37f5c0b2",
        "nyc-rideshare-congestion": "0d1c972e3aaaac686952f9106c6e07a99b14e937",
        "bank-filings-rag": "0ed6c60b1ae90eec73b660c3116e2da48e80e913",
        "bank-var-backtest": "23adb83c694354445bbb579821ae4776ed6ae15a",
        "second-look": "09792d4eb2516ff41600fc732f569edcba776729",
        "household-credit-stress": "06635bc8c5bec1d7ddd4996369fd11fef620f69a",
        "pillar3-pd-backtest": "46884be0dbb3d61700f89510f717cfbf1dde3719",
        "loan-vintage-monitor": "aac310ad0f26dd2233fcc68b1e3f7374150faaac",
        "retail-search-ranking": "0ebe335afed491e03fca97f831b4a4579ab9eaf8",
        "promo-uplift": "ef5b802ed77686da6343c2d7ae010ebd27814ab0",
        "customer-value": "a4ba6bbb42e71d1440e6073afd0c3680b32c32aa",
    }


def test_render_skips_a_project_with_no_numbers() -> None:
    """A repo entry with an empty number list must never be fetched (per ADR 0002:
    it gets no number)."""

    class ExplodingForNoMetricRepos(rr.OfflineFetcher):
        def commit(self, repo: str) -> str:
            if repo == "rules-only":
                raise AssertionError("should never fetch a commit for a repo with no numbers")
            return super().commit(repo)

    extra = rr.ProjectConfig(
        repo="rules-only", metrics_file="", numbers=(), what="Rules.", finding="None."
    )
    config = [*real_config(), extra]
    rendered, sources = rr.render(real_template(), config, ExplodingForNoMetricRepos(FIXTURES))
    assert "rules-only" not in sources
    row = next(line for line in rendered.splitlines() if line.startswith("| [rules-only]"))
    assert row.endswith(f"| {rr.NO_NUMBER_TEXT} |")


def test_a_number_may_come_from_another_file_and_be_shown_unsigned() -> None:
    fetcher = rr.OfflineFetcher(FIXTURES)
    commit = fetcher.commit("nyc-rideshare-congestion")
    data = json.loads(fetcher.read("nyc-rideshare-congestion", commit, "reports/extended.json"))
    node = data["triple_difference"]["trips_per_day_both_platforms"]
    assert rr.json_value(node, "interval_zone_as_percent.0") < 0
    assert rr.json_value(data, "triple_difference.trips_per_day_both_platforms.effect") < 0
    with pytest.raises(rr.RenderError):
        rr.json_value(node, "interval_zone_as_percent.5")


def test_table_has_one_row_per_project_in_config_order() -> None:
    rendered, _ = rr.render(real_template(), real_config(), rr.OfflineFetcher(FIXTURES))
    rows = [line for line in rendered.splitlines() if line.startswith("| [")]
    assert [row.split("]")[0][3:] for row in rows] == [p.repo for p in real_config()]


def test_a_sixth_project_is_one_config_entry(tmp_path: Path) -> None:
    """ADR 0003: adding a project adds a row, with no change to the template."""
    extra = tmp_path / "projects.toml"
    extra.write_text(
        (ROOT / "projects.toml").read_text(encoding="utf-8")
        + '\n[[project]]\nrepo = "made-up-repo"\nmetrics = false\n'
        + 'what = "Made up for this test."\nfinding = "None."\n',
        encoding="utf-8",
    )
    config = rr.load_config(extra)
    assert len(config) == len(real_config()) + 1
    rendered, _ = rr.render(real_template(), config, rr.OfflineFetcher(FIXTURES))
    rows = [line for line in rendered.splitlines() if line.startswith("| [")]
    assert len(rows) == len(config)
    assert rows[-1].startswith("| [made-up-repo](https://github.com/Iliya-Valizadeh/made-up-repo)")


def test_load_config_refuses_numbers_on_a_repo_with_no_metrics(tmp_path: Path) -> None:
    bad = tmp_path / "projects.toml"
    bad.write_text(
        '[[project]]\nrepo = "x"\nmetrics = false\n'
        '[[project.number]]\nid = "x.n"\npath = "n"\nrow = "r"\n',
        encoding="utf-8",
    )
    with pytest.raises(rr.RenderError, match="metrics = false"):
        rr.load_config(bad)


def test_load_config_needs_a_metrics_file(tmp_path: Path) -> None:
    bad = tmp_path / "projects.toml"
    bad.write_text('[[project]]\nrepo = "x"\n', encoding="utf-8")
    with pytest.raises(rr.RenderError, match="no metrics_file"):
        rr.load_config(bad)


def test_table_cell_refuses_a_pipe() -> None:
    with pytest.raises(rr.RenderError, match="may not contain"):
        rr.table_cell("a | b")


def test_render_fails_when_a_synthetic_number_has_no_synthetic_word() -> None:
    template = real_template() + "\nRecall was {{ second_look.recurring_recall }}.\n"
    with pytest.raises(rr.RenderError, match="synthetic"):
        rr.render(template, real_config(), rr.OfflineFetcher(FIXTURES))


def test_every_second_look_number_is_marked_synthetic() -> None:
    second_look = next(p for p in real_config() if p.repo == "second-look")
    assert second_look.numbers
    assert all(n.synthetic for n in second_look.numbers)


def test_render_is_idempotent() -> None:
    first, _ = rr.render(real_template(), real_config(), rr.OfflineFetcher(FIXTURES))
    second, _ = rr.render(real_template(), real_config(), rr.OfflineFetcher(FIXTURES))
    assert first == second


# --- render: error cases -----------------------------------------------------------------


def test_render_fails_on_unknown_placeholder() -> None:
    template = real_template() + "\n{{ nonsense.value }}\n"
    with pytest.raises(rr.RenderError, match="not in projects.toml"):
        rr.render(template, real_config(), rr.OfflineFetcher(FIXTURES))


def test_render_fails_on_unused_config_number() -> None:
    extra = rr.ProjectConfig(
        repo="second-look",
        metrics_file="reports/metrics.json",
        numbers=(
            rr.NumberConfig(
                id="second_look.recall",
                path="engine.recurring.recall.value",
                row="Recurring recall",
                decimals=4,
                percent=False,
                thousands=False,
            ),
        ),
    )
    with pytest.raises(rr.RenderError, match="never shows"):
        rr.render(real_template(), [*real_config(), extra], rr.OfflineFetcher(FIXTURES))


def test_render_fails_when_claims_row_missing() -> None:
    config = config_with_number_changed(
        "bank_filings_rag.n_verified", row="This row does not exist"
    )
    with pytest.raises(rr.RenderError, match="no row"):
        rr.render(real_template(), config, rr.OfflineFetcher(FIXTURES))


def test_render_fails_when_source_cell_does_not_cover_path() -> None:
    config = config_with_number_changed(
        "credit_risk_scorecard.lightgbm_roc_auc",
        row="Retrain trigger (lower bound of test interval)",
    )
    with pytest.raises(rr.RenderError, match="does not cover"):
        rr.render(real_template(), config, rr.OfflineFetcher(FIXTURES))


class _FakeFetcher(rr.Fetcher):
    """A fetcher over hand-built strings, for a case the real fixtures can't reach:
    a row whose Source cell really does cover the path, but whose Value cell
    doesn't hold the number the source file gives."""

    def __init__(self, metrics: dict[str, Any], claims_md: str) -> None:
        self._metrics = metrics
        self._claims_md = claims_md

    def commit(self, repo: str) -> str:
        return "fake0000"

    def read(self, repo: str, commit: str, file: str) -> str:
        return json.dumps(self._metrics) if file.endswith(".json") else self._claims_md


def test_render_fails_when_value_not_in_claims_cell() -> None:
    metrics = {"n": {"verified": 12}}
    claims_md = (
        "| Claim | Value | Source | Command |\n"
        "|---|---|---|---|\n"
        "| Some claim | 99 | `reports/metrics.json#n.verified` | `make eval` |\n"
    )
    config = [
        rr.ProjectConfig(
            repo="fake-repo",
            metrics_file="reports/metrics.json",
            numbers=(
                rr.NumberConfig(
                    id="fake_repo.n",
                    path="n.verified",
                    row="Some claim",
                    decimals=0,
                    percent=False,
                    thousands=False,
                ),
            ),
        )
    ]
    with pytest.raises(rr.RenderError, match="not in CLAIMS.md"):
        rr.render("{{ fake_repo.n }}", config, _FakeFetcher(metrics, claims_md))


# --- main() / CLI --------------------------------------------------------------------------


def run_cli(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(ROOT / "scripts" / "render_readme.py"), *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
    )


def test_cli_offline_check_passes_with_no_upstream_change() -> None:
    result = run_cli("--offline", "--check")
    assert result.returncode == 0
    assert "already up to date" in result.stdout


def test_cli_writes_readme_only_when_changed(tmp_path: Path) -> None:
    """Run the renderer in a scratch copy of the repo; a second run writes nothing new."""
    import shutil

    work = tmp_path / "repo"
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__"))
    (work / "README.md").unlink()

    first = subprocess.run(
        [sys.executable, "scripts/render_readme.py", "--offline"],
        cwd=work,
        capture_output=True,
        text=True,
    )
    assert first.returncode == 0
    assert "wrote README.md" in first.stdout
    written = (work / "README.md").read_text(encoding="utf-8")
    assert written == (ROOT / "README.md").read_text(encoding="utf-8")

    second = subprocess.run(
        [sys.executable, "scripts/render_readme.py", "--offline"],
        cwd=work,
        capture_output=True,
        text=True,
    )
    assert second.returncode == 0
    assert "already up to date, not written" in second.stdout


def test_cli_check_exits_nonzero_on_missing_readme(tmp_path: Path) -> None:
    import shutil

    work = tmp_path / "repo2"
    shutil.copytree(ROOT, work, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__"))
    (work / "README.md").unlink()
    (work / "data" / "sources.json").unlink()

    result = subprocess.run(
        [sys.executable, "scripts/render_readme.py", "--offline", "--check"],
        cwd=work,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 1
    assert "would change" in result.stdout


def test_main_handles_render_error(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def boom(*_args: object, **_kwargs: object) -> tuple[str, dict[str, str]]:
        raise rr.RenderError("boom")

    monkeypatch.setattr(rr, "render", boom)
    assert rr.main(["--offline"]) == 1
    assert "render failed: boom" in capsys.readouterr().err
