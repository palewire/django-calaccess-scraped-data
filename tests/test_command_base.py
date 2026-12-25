import logging
import warnings

from calaccess_scraped.management.commands import CalAccessCommand


def test_warn_uses_logger_warning(caplog):
    """CalAccessCommand.warn logs with Logger.warning, not the deprecated Logger.warn."""
    command = CalAccessCommand()
    with warnings.catch_warnings():
        warnings.simplefilter("error", DeprecationWarning)
        with caplog.at_level(logging.WARNING):
            command.warn("careful")
    assert [r.getMessage() for r in caplog.records] == ["careful"]
    assert caplog.records[0].levelno == logging.WARNING
