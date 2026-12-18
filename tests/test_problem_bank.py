import pytest

from interview_coach.problem_bank import get_problem, list_problems


def test_problem_bank_contains_two_sum() -> None:
    slugs = {problem.slug for problem in list_problems()}
    assert "two-sum" in slugs


def test_get_problem_returns_problem() -> None:
    problem = get_problem("two-sum")
    assert problem.title == "Two Sum"
    assert "hash-map" in problem.topics


def test_get_problem_rejects_unknown_slug() -> None:
    with pytest.raises(KeyError, match="Unknown problem"):
        get_problem("does-not-exist")
