"""General utilities for the application."""

from pathlib import Path

default_app_config = "calaccess_scraped.apps.CalAccessScrapedConfig"


def get_data_directory() -> str:
    """Return the directory that holds the scraped data files.

    Returns:
        The path of the packaged ``data`` directory.

    Examples:
        >>> get_data_directory().endswith("data")
        True
    """
    return str(Path(__file__).parent / "data")


def get_html_directory() -> str:
    """Return the directory that holds the raw HTML to scrape.

    Returns:
        The path of the packaged ``html`` directory.

    Examples:
        >>> get_html_directory().endswith("html")
        True
    """
    return str(Path(__file__).parent / "html")
