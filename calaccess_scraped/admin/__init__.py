"""Import all of the admins from submodules and thread them together."""

from .base import BaseAdmin
from .candidates import (
    CandidateAdmin,
    CandidateCommitteeAdmin,
    CandidateElectionAdmin,
)
from .incumbents import (
    IncumbentAdmin,
    IncumbentElectionAdmin,
)
from .propositions import (
    PropositionAdmin,
    PropositionCommitteeAdmin,
    PropositionElectionAdmin,
)
from .tracking import (
    ScrapedDataVersionAdmin,
)

__all__ = (
    "BaseAdmin",
    "CandidateAdmin",
    "CandidateCommitteeAdmin",
    "CandidateElectionAdmin",
    "IncumbentAdmin",
    "IncumbentElectionAdmin",
    "PropositionAdmin",
    "PropositionCommitteeAdmin",
    "PropositionElectionAdmin",
    "ScrapedDataVersionAdmin",
)
