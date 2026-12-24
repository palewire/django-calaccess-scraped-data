"""Models for storing election information scraped from the CAL-ACCESS website."""

from django.db import models

from calaccess_scraped.models.base import BaseScrapedElection


class CandidateElection(BaseScrapedElection):
    """An election day scraped as part of the `scrapecalaccesscandidates` command."""

    scraped_id = models.CharField(
        verbose_name="election identification number",
        max_length=3,
        blank=True,
    )
    sort_index = models.IntegerField(
        null=True,
        help_text="The index value is used to preserve sorting of elections, "
        "since multiple elections may occur in a year. A greater sort "
        "index corresponds to a more recent election.",
    )

    def __str__(self) -> str:
        """Return a readable name for the record."""
        return self.name
