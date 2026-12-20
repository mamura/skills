from dataclasses import dataclass, field
from enum import StrEnum
from pathlib import Path


class Severity(StrEnum):
    ERROR = "error"
    WARNING = "warning"
    INFO = "info"

@dataclass(frozen=True, slots=True)
class ValidationIssue:
    severity: Severity
    code: str
    message: str
    file: Path | None = None
    line: int | None = None

@dataclass(slots=True)
class ValidationResult:
    name: str
    issues: list[ValidationIssue] = field(default_factory=list)

    @property
    def errors(self) -> list[ValidationIssue]:
        return [
            issue
            for issue in self.issues
            if issue.severity == Severity.ERROR
        ]

    @property
    def warnings(self) -> list[ValidationIssue]:
        return [
            issue
            for issue in self.issues
            if issue.severity == Severity.WARNING
        ]

    @property
    def passed(self) -> bool:
        return not self.errors

    def add_issue(self, issue: ValidationIssue) -> None:
        self.issues.append(issue)