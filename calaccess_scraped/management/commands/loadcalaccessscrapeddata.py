"""Run all scraper commands."""

# Files
import csv
import pathlib
from typing import Any, cast

# Time
from django.core.management.base import CommandParser
from django.utils.timezone import now

# Django
from calaccess_scraped import get_data_directory, models
from calaccess_scraped.management.commands import CalAccessCommand
from calaccess_scraped.models.base import BaseScrapedModel


class Command(CalAccessCommand):
    """Run all scraper commands."""

    help = "Scrape CAL-ACCESS data and sync it with the database"
    data_dir = get_data_directory()

    def add_arguments(self, parser: CommandParser) -> None:
        """Adds custom arguments specific to this command."""
        parser.add_argument(
            "--flush",
            action="store_true",
            dest="force_flush",
            default=False,
            help="Flush database tables",
        )

    def handle(self, *args: object, **options: object) -> None:
        """Make it happen."""
        super().handle(*args, **options)

        # Parse the arguments
        self.force_flush = options.get("force_flush")

        # Flush, if asked for.
        if self.force_flush:
            self.flush()

        # Sync the scrape with the database.
        self.sync()

    def flush(self) -> None:
        """Delete records form related database tables."""
        self.log("Flushing database")
        models.PropositionCommittee.objects.all().delete()
        models.Proposition.objects.all().delete()
        models.PropositionElection.objects.all().delete()
        models.Candidate.objects.all().delete()
        models.CandidateElection.objects.all().delete()
        models.Incumbent.objects.all().delete()
        models.IncumbentElection.objects.all().delete()

    def open_csv(self, model: type[BaseScrapedModel]) -> list[dict[str, str]]:
        """Returns a DictReader with all the scraped records for the provided model."""
        file_name = f"{model().klass_name}Item.csv"
        file_path = pathlib.Path(self.data_dir) / file_name
        with file_path.open() as file_obj:
            file_reader = list(csv.DictReader(file_obj))
            if self.verbosity:
                self.log(
                    f"Syncing {len(file_reader)} {model().klass_name} scraped items"
                )
            return cast("list[dict[str, str]]", file_reader)

    def save_row(self, model: type[BaseScrapedModel], **row: object) -> None:
        """Syncs a CSV row of data to the provided model."""
        lookup: dict[str, Any] = dict(row)
        obj, created = model.objects.get_or_create(**lookup)
        if created and (self.verbosity or 0) > 2:
            self.log(f"Created {obj.klass_name}: {obj}")
        if not created:
            obj.last_modified = now()
            obj.save()

    def sync(self) -> None:
        """Syncs the scraped data with the database, model by model and row by row."""
        # Load the models one by one.
        for d in self.open_csv(models.PropositionElection):
            self.save_row(models.PropositionElection, name=d["name"], url=d["url"])

        for d in self.open_csv(models.Proposition):
            self.save_row(
                models.Proposition,
                name=d["name"],
                scraped_id=d["id"],
                url=d["url"],
                election=models.PropositionElection.objects.get(
                    name=d["election_name"]
                ),
            )

        for d in self.open_csv(models.PropositionCommittee):
            self.save_row(
                models.PropositionCommittee,
                name=d["name"],
                scraped_id=d["id"],
                position=d["position"],
                url=d["url"],
                proposition=models.Proposition.objects.get(name=d["proposition_name"]),
            )

        for d in self.open_csv(models.IncumbentElection):
            self.save_row(
                models.IncumbentElection,
                session=d["session"],
                name=d["name"],
                date=d["date"],
                url=d["url"],
            )

        for d in self.open_csv(models.Incumbent):
            self.save_row(
                models.Incumbent,
                session=d["session"],
                category=d["category"],
                office_name=d["office"],
                name=d["name"],
                url=d["url"],
                scraped_id=d["id"],
            )

        for d in self.open_csv(models.CandidateElection):
            self.save_row(
                models.CandidateElection,
                name=d["name"],
                scraped_id=d["id"],
                url=d["url"],
            )

        for d in self.open_csv(models.Candidate):
            self.save_row(
                models.Candidate,
                name=d["name"],
                scraped_id=d["id"],
                office_name=d["office"],
                url=d["url"],
                election=models.CandidateElection.objects.get(
                    scraped_id=d["election_id"]
                ),
            )
