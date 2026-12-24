"""Base classes for custom management commands."""

import logging
import re

from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.termcolors import colorize

logger = logging.getLogger(__name__)


class CalAccessCommand(BaseCommand):
    """Base class for all custom CalAccess-related management commands."""

    def handle(self, *args: object, **options: object) -> None:
        """Set options common to all commands.

        Any command subclassing this object should implement its own
        handle method, as is standard in Django, and run this method
        via a super call to inherit its functionality.

        Args:
            *args: Positional arguments from Django. Ignored.
            **options: Command options from Django. ``verbosity`` and
                ``no_color`` are read.
        """
        # Set global options
        verbosity = options.get("verbosity")
        self.verbosity = verbosity if isinstance(verbosity, int) else None
        self.no_color = bool(options.get("no_color"))

        # Start the clock
        self.start_datetime = timezone.now()

    @staticmethod
    def get_group(match: re.Match[str] | None, index: int = 1) -> str:
        """Return one group from a regular expression match.

        Args:
            match: The result of ``re.match`` or ``re.search``.
            index: Which group to return. Defaults to the first.

        Returns:
            The text of the requested group.

        Raises:
            ValueError: If the pattern did not match.
        """
        if match is None:
            raise ValueError("The pattern did not match the scraped text")
        return str(match.group(index))

    def header(self, string: str) -> None:
        """Writes out a string to stdout formatted to look like a header."""
        logger.debug(string)
        if not getattr(self, "no_color", None):
            string = colorize(string, fg="cyan", opts=("bold",))
        self.stdout.write(string)

    def log(self, string: str) -> None:
        """Writes out a string to stdout formatted to look like a standard line."""
        logger.debug(string)
        if not getattr(self, "no_color", None):
            string = colorize(f"{string}", fg="white")
        self.stdout.write(string)

    def success(self, string: str) -> None:
        """Writes out a string to stdout formatted green to communicate success."""
        logger.debug(string)
        if not getattr(self, "no_color", None):
            string = colorize(string, fg="green")
        self.stdout.write(string)

    def warn(self, string: str) -> None:
        """Writes string to stdout formatted yellow to communicate a warning."""
        logger.warning(string)
        if not getattr(self, "no_color", None):
            string = colorize(string, fg="yellow")
        self.stdout.write(string)

    def failure(self, string: str) -> None:
        """Writes string to stdout formatted red to communicate failure."""
        logger.error(string)
        if not getattr(self, "no_color", None):
            string = colorize(string, fg="red")
        self.stdout.write(string)

    def duration(self) -> None:
        """Calculates how long command has been running and writes it to stdout."""
        duration = timezone.now() - self.start_datetime
        self.stdout.write(f"Duration: {duration!s}")
        logger.debug("Duration: %s", duration)

    def __str__(self) -> str:
        """Return a readable name for the record."""
        return re.sub(r"(.+\.)*", "", self.__class__.__module__)
