from enum import Enum
from dataclasses import dataclass


class FixClass(str, Enum):
    AUTO_SAFE = "AUTO_SAFE"
    AUTO_DANGEROUS = "AUTO_DANGEROUS"
    MANUAL_ONLY = "MANUAL_ONLY"
    IGNORE = "IGNORE"


@dataclass
class Fix:
    id: int
    title: str
    command: str
    fix_class: FixClass
    rationale: str
