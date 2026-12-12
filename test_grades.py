# test_grades.py – ACTIVITY 2 STARTER
# Goal: at least 8 tests, use @pytest.mark.parametrize at least once,
#       and reach at least 90% coverage of grades.py.
#
# Run:   python -m pytest -v
#        python -m pytest --cov=grades --cov-report=term-missing
import pytest

from grades import compute_final_grade, remark


# ---------------------------------------------------------------------
# EXAMPLE (keep it – it counts as 1 of your 8 tests)
# Arrange – Act – Assert, like Slide 17.
# ---------------------------------------------------------------------
def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90             # Arrange
    result = compute_final_grade(prelim, midterm, finals)   # Act
    assert result == pytest.approx(85.5)             # Assert: 24 + 25.5 + 36
    # Tip: use pytest.approx() when comparing decimals (floats).


@pytest.mark.parametrize(
    "prelim, midterm, finals, expected",
    [
        (80, 85, 90, 85.5),
        (70, 75, 78, 74.7),
        (88.5, 91.2, 84.7, 87.79),
    ],
)
def test_compute_final_grade_normal(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


def test_compute_final_grade_all_zeros():
    assert compute_final_grade(0, 0, 0) == pytest.approx(0.0)


def test_compute_final_grade_all_hundreds():
    assert compute_final_grade(100, 100, 100) == pytest.approx(100.0)


# ---------------------------------------------------------------------
# TODO 3 – THE PASSING BOUNDARY (remark)
#   74.99 -> ?    75 -> ?    (and maybe 75.01, 0, 100)
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# TODO 4 – INVALID SCORES
#   Scores below 0 or above 100 must raise ValueError.
#   Check each position (prelim, midterm, finals), e.g. -1 and 101.
#       with pytest.raises(ValueError):
#           compute_final_grade(...)
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# TODO 5 (optional) – ROUNDING
#   The result is rounded to 2 decimals. Find inputs that prove it.
# ---------------------------------------------------------------------
