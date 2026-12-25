import csv
from pathlib import Path

import pytest
from django.core.management import call_command

from calaccess_scraped import get_data_directory, get_html_directory
from calaccess_scraped.management.commands import (
    scrapecalaccesscandidates,
    scrapecalaccessincumbents,
    scrapecalaccesspropositions,
)

SCRAPERS = [
    (
        "scrapecalaccesscandidates",
        scrapecalaccesscandidates,
        ["CandidateElectionItem.csv", "CandidateItem.csv"],
    ),
    (
        "scrapecalaccessincumbents",
        scrapecalaccessincumbents,
        ["IncumbentElectionItem.csv", "IncumbentItem.csv"],
    ),
    (
        "scrapecalaccesspropositions",
        scrapecalaccesspropositions,
        [
            "PropositionElectionItem.csv",
            "PropositionItem.csv",
            "PropositionCommitteeItem.csv",
        ],
    ),
]


def read_rows(path: Path) -> list[tuple]:
    with path.open() as f:
        return sorted(tuple(sorted(row.items())) for row in csv.DictReader(f))


@pytest.mark.parametrize(("command", "module", "files"), SCRAPERS)
def test_scraper_reproduces_saved_csv(command, module, files, tmp_path, monkeypatch):
    """Scraping the saved HTML writes the same rows as the CSV files in the package."""
    monkeypatch.setattr(module.Command, "data_dir", str(tmp_path))
    call_command(command, verbosity=0)
    for name in files:
        assert read_rows(tmp_path / name) == read_rows(
            Path(get_data_directory()) / name
        )


def test_directories_exist():
    assert Path(get_data_directory()).is_dir()
    assert Path(get_html_directory()).is_dir()


@pytest.mark.filterwarnings("error:.*findAll.*:DeprecationWarning")
@pytest.mark.parametrize(("command", "module", "files"), SCRAPERS)
def test_scrapers_avoid_deprecated_findall(
    command, module, files, tmp_path, monkeypatch
):
    """The scrapers use find_all, since Beautiful Soup deprecated the findAll spelling."""
    monkeypatch.setattr(module.Command, "data_dir", str(tmp_path))
    call_command(command, verbosity=0)
