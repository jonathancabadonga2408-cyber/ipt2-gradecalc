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


@pytest.mark.parametrize(
    "final_grade, expected_remark",
    [
        (74.99, "FAILED"),
        (75.0, "PASSED"),
        (75.01, "PASSED"),
        (0.0, "FAILED"),
        (100.0, "PASSED"),
    ],
)
def test_remark_boundaries(final_grade, expected_remark):
    assert remark(final_grade) == expected_remark


@pytest.mark.parametrize(
    "prelim, midterm, finals",
    [
        (-1, 80, 80),     # prelim below 0
        (101, 80, 80),    # prelim above 100
        (80, -0.1, 80),   # midterm below 0
        (80, 100.5, 80),  # midterm above 100
        (80, 80, -5),     # finals below 0
        (80, 80, 150),    # finals above 100
    ],
)
def test_compute_final_grade_invalid_scores(prelim, midterm, finals):
    with pytest.raises(ValueError, match="Scores must be 0-100"):
        compute_final_grade(prelim, midterm, finals)


# ---------------------------------------------------------------------
# TODO 5 (optional) – ROUNDING
#   The result is rounded to 2 decimals. Find inputs that prove it.
# ---------------------------------------------------------------------
