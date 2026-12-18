from interview_coach.problem_bank import get_problem
from interview_coach.runner import run_solution


def good_two_sum(nums: list[int], target: int) -> list[int]:
    seen: dict[int, int] = {}

    for index, value in enumerate(nums):
        needed = target - value
        if needed in seen:
            return [seen[needed], index]
        seen[value] = index

    return []


def bad_two_sum(nums: list[int], target: int) -> list[int]:
    return [0, 0]


def test_runner_accepts_correct_solution() -> None:
    result = run_solution(get_problem("two-sum"), good_two_sum)
    assert result.all_passed
    assert result.passed == result.total == 3


def test_runner_reports_failures() -> None:
    result = run_solution(get_problem("two-sum"), bad_two_sum)
    assert not result.all_passed
    assert result.passed < result.total
