from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class TestCase:
    args: tuple[Any, ...]
    expected: Any


@dataclass(frozen=True)
class CodingProblem:
    slug: str
    title: str
    difficulty: str
    topics: tuple[str, ...]
    prompt: str
    test_cases: tuple[TestCase, ...] = field(default_factory=tuple)
