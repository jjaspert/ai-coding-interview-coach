from dataclasses import dataclass
from typing import Any, Callable

from .models import CodingProblem


@dataclass(frozen=True)
class CaseResult:
    passed: bool
    actual: Any
    expected: Any


@dataclass(frozen=True)
class RunResult:
    passed: int
    total: int
    cases: tuple[CaseResult, ...]

    @property
    def all_passed(self) -> bool:
        return self.passed == self.total


def run_solution(problem: CodingProblem, solution: Callable[..., Any]) -> RunResult:
    results: list[CaseResult] = []

    for case in problem.test_cases:
        actual = solution(*case.args)
        results.append(
            CaseResult(
                passed=actual == case.expected,
                actual=actual,
                expected=case.expected,
            )
        )

    passed = sum(result.passed for result in results)
    return RunResult(
        passed=passed,
        total=len(results),
        cases=tuple(results),
    )
