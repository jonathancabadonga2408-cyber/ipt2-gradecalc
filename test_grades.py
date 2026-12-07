import pytest

from grades import compute_final_grade, remark


def test_typical_scores():
    prelim, midterm, finals = 80, 85, 90
    result = compute_final_grade(prelim, midterm, finals)
    assert result == pytest.approx(85.5)


@pytest.mark.parametrize(
    ("prelim", "midterm", "finals", "expected"),
    [
        (70, 80, 90, 81),
        (100, 100, 100, 100),
        (50, 60, 70, 61),
        (75, 85, 95, 86),
    ],
)
def test_normal_score_sets(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("prelim", "midterm", "finals", "expected"),
    [
        (0, 0, 0, 0),
        (100, 100, 100, 100),
    ],
)
def test_zero_and_full_scores(prelim, midterm, finals, expected):
    assert compute_final_grade(prelim, midterm, finals) == pytest.approx(expected)


@pytest.mark.parametrize(
    ("final_grade", "expected"),
    [
        (74.99, "FAILED"),
        (75, "PASSED"),
        (75.01, "PASSED"),
        (0, "FAILED"),
        (100, "PASSED"),
    ],
)
def test_remark_boundaries(final_grade, expected):
    assert remark(final_grade) == expected


@pytest.mark.parametrize(
    ("prelim", "midterm", "finals"),
    [
        (-1, 80, 90),
        (101, 80, 90),
        (80, -1, 90),
        (80, 101, 90),
        (80, 85, -1),
        (80, 85, 101),
    ],
)
def test_invalid_scores_raise_value_error(prelim, midterm, finals):
    with pytest.raises(ValueError, match="Scores must be 0-100"):
        compute_final_grade(prelim, midterm, finals)


def test_result_is_rounded_to_two_decimal_places():
    assert compute_final_grade(33.34, 66.68, 100) == 70.01
