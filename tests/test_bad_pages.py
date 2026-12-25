import re

import pytest
from django.core.management import call_command

from calaccess_scraped.management.commands import (
    CalAccessCommand,
    scrapecalaccesscandidates,
)

CANDIDATE_PAGE = """
<html><body>
<a href="list.aspx?view=certified&electNav=7">x</a><span>2020 GENERAL</span>
<a name="governor"><span class="hdr14">Statewide</span>
<table><tr><td>
<span class="hdr13">GOVERNOR</span>
<a class="sublink2" href="{href}">Jane Doe</a>
</td></tr></table></a>
</body></html>
"""


def test_get_group_returns_the_group():
    assert CalAccessCommand.get_group(re.match(r"a(\d+)", "a42")) == "42"


def test_get_group_raises_clear_error_without_a_match():
    with pytest.raises(ValueError, match="did not match"):
        CalAccessCommand.get_group(re.match(r"a(\d+)", "b"))


def test_scraper_raises_clear_error_on_unexpected_page(tmp_path, monkeypatch):
    """A candidate link without an id gives a ValueError, not an AttributeError on None."""
    html_dir = tmp_path / "html"
    (html_dir / "candidates").mkdir(parents=True)
    (html_dir / "candidates" / "7.html").write_text(
        CANDIDATE_PAGE.format(href="detail.aspx?no-id-here")
    )
    monkeypatch.setattr(scrapecalaccesscandidates.Command, "html_dir", str(html_dir))
    monkeypatch.setattr(scrapecalaccesscandidates.Command, "data_dir", str(tmp_path))
    with pytest.raises(ValueError, match="did not match"):
        call_command("scrapecalaccesscandidates", verbosity=0)


def test_scraper_reads_the_id_from_a_good_page(tmp_path, monkeypatch):
    html_dir = tmp_path / "html"
    (html_dir / "candidates").mkdir(parents=True)
    (html_dir / "candidates" / "7.html").write_text(
        CANDIDATE_PAGE.format(href="detail.aspx?id=123")
    )
    monkeypatch.setattr(scrapecalaccesscandidates.Command, "html_dir", str(html_dir))
    monkeypatch.setattr(scrapecalaccesscandidates.Command, "data_dir", str(tmp_path))
    call_command("scrapecalaccesscandidates", verbosity=0)
    assert ",123," in (tmp_path / "CandidateItem.csv").read_text()
