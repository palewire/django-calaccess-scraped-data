"""
Base classes for custom management commands.
"""

import re
import logging
from django.utils import timezone
from django.utils.termcolors import colorize
from django.core.management.base import BaseCommand

logger = logging.getLogger(__name__)


class CalAccessCommand(BaseCommand):
    """
    Base class for all custom CalAccess-related management commands.
    """

    def handle(self, *args, **options):
        """
        Sets options common to all commands.

        Any command subclassing this object should implement its own
        handle method, as is standard in Django, and run this method
        via a super call to inherit its functionality.
        """
        # Set global options
        self.verbosity = options.get("verbosity")
        self.no_color = options.get("no_color")

        # Start the clock
        self.start_datetime = timezone.now()

    def header(self, string):
        """
        Writes out a string to stdout formatted to look like a header.
        """
        logger.debug(string)
        if not getattr(self, "no_color", None):
            string = colorize(string, fg="cyan", opts=("bold",))
        self.stdout.write(string)

    def log(self, string):
        """
        Writes out a string to stdout formatted to look like a standard line.
        """
        logger.debug(string)
        if not getattr(self, "no_color", None):
            string = colorize("%s" % string, fg="white")
        self.stdout.write(string)

    def success(self, string):
        """
        Writes out a string to stdout formatted green to communicate success.
        """
        logger.debug(string)
        if not getattr(self, "no_color", None):
            string = colorize(string, fg="green")
        self.stdout.write(string)

    def warn(self, string):
        """
        Writes string to stdout formatted yellow to communicate a warning.
        """
        logger.warning(string)
        if not getattr(self, "no_color", None):
            string = colorize(string, fg="yellow")
        self.stdout.write(string)

    def failure(self, string):
        """
        Writes string to stdout formatted red to communicate failure.
        """
        logger.error(string)
        if not getattr(self, "no_color", None):
            string = colorize(string, fg="red")
        self.stdout.write(string)

    def duration(self):
        """
        Calculates how long command has been running and writes it to stdout.
        """
        duration = timezone.now() - self.start_datetime
        self.stdout.write("Duration: {}".format(str(duration)))
        logger.debug("Duration: {}".format(str(duration)))

    @staticmethod
    def get_group(match, group=1):
        """
        Return a group from a regular expression match.

        Raises a ValueError that says what went wrong if the page did not
        match the expected pattern, instead of an AttributeError on None.
        """
        if match is None:
            raise ValueError("The page did not match the expected pattern.")
        return match.group(group)

    def __str__(self):
        return re.sub(r"(.+\.)*", "", self.__class__.__module__)
