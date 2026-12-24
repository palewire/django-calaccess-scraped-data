"""Models for storing proposition information scraped from the CAL-ACCESS website."""

from .committees import PropositionCommittee
from .elections import PropositionElection
from .propositions import Proposition

__all__ = (
    "Proposition",
    "PropositionCommittee",
    "PropositionElection",
)
