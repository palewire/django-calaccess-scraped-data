"""Models for storing election information scraped from the CAL-ACCESS website."""

from calaccess_scraped.models.base import BaseScrapedElection


class PropositionElection(BaseScrapedElection):
    """An election day scraped as part of the `scrapecalaccesspropositions` command."""

    def __str__(self) -> str:
        """Return a readable name for the record."""
        return self.name
