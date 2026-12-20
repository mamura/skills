from dataclasses import FrozenInstanceError
from pathlib import Path

import pytest

from scripts.validator.models import (
    Severity,
    ValidationIssue,
    ValidationResult,
)


@pytest.fixture
def result() -> ValidationResult:
    return ValidationResult(name="References")


class TestValidationIssue:
    def test_should_create_issue_with_all_attributes(self):
        file = Path("SKILL.md")

        issue = ValidationIssue(
            severity=Severity.ERROR,
            code="REF001",
            message="Reference file not found",
            file=file,
            line=57,
        )

        assert issue.severity == Severity.ERROR
        assert issue.code == "REF001"
        assert issue.message == "Reference file not found"
        assert issue.file == file
        assert issue.line == 57

    def test_should_create_issue_without_file_and_line(self):
        issue = ValidationIssue(
            severity=Severity.ERROR,
            code="STR001",
            message="SKILL.md not found",
        )

        assert issue.file is None
        assert issue.line is None

    def test_should_not_allow_issue_modification(self):
        issue = ValidationIssue(
            severity=Severity.ERROR,
            code="REF001",
            message="Reference file not found",
        )

        with pytest.raises(FrozenInstanceError):
            issue.code = "REF002"


class TestValidationResult:
    def test_should_pass_without_issues(
        self,
        result: ValidationResult,
    ):
        assert result.passed
        assert result.issues == []
        assert result.errors == []
        assert result.warnings == []

    @pytest.mark.parametrize(
        ("severity", "expected"),
        [
            pytest.param(Severity.ERROR, False, id="error"),
            pytest.param(Severity.WARNING, True, id="warning"),
            pytest.param(Severity.INFO, True, id="info"),
        ],
    )
    def test_should_validate_result_by_severity(
        self,
        result: ValidationResult,
        severity: Severity,
        expected: bool,
    ):
        issue = ValidationIssue(
            severity=severity,
            code="TEST001",
            message="Test issue",
        )

        result.add_issue(issue)

        assert result.passed is expected

    def test_should_filter_issues_by_severity(
        self,
        result: ValidationResult,
    ):
        error = ValidationIssue(
            severity=Severity.ERROR,
            code="REF001",
            message="Reference file not found",
        )

        warning = ValidationIssue(
            severity=Severity.WARNING,
            code="REF002",
            message="Unused reference file",
        )

        info = ValidationIssue(
            severity=Severity.INFO,
            code="REF003",
            message="Reference processed",
        )

        result.add_issue(error)
        result.add_issue(warning)
        result.add_issue(info)

        assert len(result.issues) == 3
        assert result.errors == [error]
        assert result.warnings == [warning]
        assert not result.passed

    def test_should_not_share_issues_between_instances(self):
        first = ValidationResult(name="References")
        second = ValidationResult(name="Structure")

        first.add_issue(
            ValidationIssue(
                severity=Severity.ERROR,
                code="REF001",
                message="Reference file not found",
            )
        )

        assert len(first.issues) == 1
        assert second.issues == []
        assert first.issues is not second.issues

        assert not first.passed
        assert second.passed
