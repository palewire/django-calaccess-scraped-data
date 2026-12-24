"""Models for storing incumbent information scraped from the CAL-ACCESS website."""

from django.db import models

from .base import (
    BaseScrapedElection,
    BaseScrapedModel,
)


class Incumbent(BaseScrapedModel):
    """An incumbent state official scraped from the California Secretary of State's site."""

    session = models.IntegerField(
        verbose_name="session start year",
    )
    category = models.CharField(
        verbose_name="office category",
        max_length=100,
    )
    office_name = models.CharField(
        verbose_name="name of the office",
        max_length=100,
    )
    name = models.CharField(
        verbose_name="name of the incumbent",
        max_length=200,
    )
    scraped_id = models.CharField(
        verbose_name="scraped identification number",
        max_length=7,
    )

    def __str__(self) -> str:
        """Return a readable name for the record."""
        return self.name


class IncumbentElection(BaseScrapedElection):
    """An election day scraped as part of the `scrapecalaccessincumbents` command."""

    session = models.IntegerField(
        verbose_name="session start year",
    )
    date = models.DateField(
        verbose_name="election date",
    )

    def __str__(self) -> str:
        """Return a readable name for the record."""
        return self.name
