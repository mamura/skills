from abc import ABC, abstractmethod
from pathlib import Path

from ..models import ValidationResult


class ValidationRule(ABC):
    @property
    @abstractmethod
    def name(self) -> str:
        """Return the rule name."""

    @abstractmethod
    def validate(self, skill_path: Path) -> ValidationResult:
        """Check one skill directory."""
