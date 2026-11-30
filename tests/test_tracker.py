"""Check that PROBLEM_TRACKER.md lists every exercise file (keeps docs in sync)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_every_exercise_is_tracked():
    tracker = (ROOT / "PROBLEM_TRACKER.md").read_text(encoding="utf-8")
    exercises = [p for p in ROOT.glob("**/Exercises/*.md") if ".git" not in p.parts]
    assert exercises
    missing = [p.relative_to(ROOT).as_posix() for p in exercises
               if p.relative_to(ROOT).as_posix() not in tracker]
    assert missing == []


def test_every_exercise_has_a_solution():
    for ex in ROOT.glob("**/Exercises/*.md"):
        sol = ex.parent.parent / "Solutions" / (ex.stem + ".py")
        assert sol.exists(), f"missing solution for {ex.name}"
