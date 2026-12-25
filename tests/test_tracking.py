from django.utils import timezone

from calaccess_scraped.models import ScrapedDataVersion


def test_update_stalled_when_started_but_not_finished():
    """A version that started but has no finish time is stalled."""
    version = ScrapedDataVersion(
        process_start_datetime=timezone.now(),
        process_finish_datetime=None,
    )
    assert version.update_stalled is True
    assert version.update_completed is False


def test_update_not_stalled_when_finished():
    """A version with a finish time is complete, not stalled."""
    version = ScrapedDataVersion(
        process_start_datetime=timezone.now(),
        process_finish_datetime=timezone.now(),
    )
    assert version.update_stalled is False
    assert version.update_completed is True
