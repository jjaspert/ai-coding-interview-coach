import runpy
from pathlib import Path


def test_workspace_exposes_student_entry_point() -> None:
    path = Path(__file__).resolve().parents[1] / "solutions" / "two_sum.py"
    solve = runpy.run_path(str(path))["solve"]
    assert callable(solve)
    # The exercise may be completed later; do not require it to remain a stub.
    try:
        result = solve([2, 7, 11, 15], 9)
    except NotImplementedError:
        return
    assert result == [0, 1]
