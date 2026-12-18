from .models import CodingProblem, TestCase


PROBLEMS: dict[str, CodingProblem] = {
    "two-sum": CodingProblem(
        slug="two-sum",
        title="Two Sum",
        difficulty="easy",
        topics=("array", "hash-map"),
        prompt=(
            "Return the indices of two numbers whose values add up to target. "
            "Assume exactly one valid answer exists."
        ),
        test_cases=(
            TestCase(args=([2, 7, 11, 15], 9), expected=[0, 1]),
            TestCase(args=([3, 2, 4], 6), expected=[1, 2]),
            TestCase(args=([3, 3], 6), expected=[0, 1]),
        ),
    ),
}


def list_problems() -> list[CodingProblem]:
    return list(PROBLEMS.values())


def get_problem(slug: str) -> CodingProblem:
    try:
        return PROBLEMS[slug]
    except KeyError as exc:
        raise KeyError(f"Unknown problem: {slug}") from exc
