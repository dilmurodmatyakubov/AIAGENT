import pytest
from grades import calculate_average, get_highest_grade, is_valid_grade, get_status

def test_calculate_average_normal():
    grades = [85, 90, 78]
    assert calculate_average(grades) == pytest.approx(253 / 3)

def test_calculate_average_empty():
    grades = []
    assert calculate_average(grades) == 0

def test_calculate_average_single():
    grades = [100]
    assert calculate_average(grades) == 100

def test_get_highest_grade_normal():
    grades = [85, 90, 78]
    assert get_highest_grade(grades) == 90

def test_get_highest_grade_empty():
    grades = []
    assert get_highest_grade(grades) == 0

def test_get_highest_grade_single():
    grades = [100]
    assert get_highest_grade(grades) == 100

def test_is_valid_grade_valid():
    assert is_valid_grade(0) == True
    assert is_valid_grade(100) == True
    assert is_valid_grade(75) == True

def test_is_valid_grade_invalid():
    assert is_valid_grade(-1) == False
    assert is_valid_grade(101) == False
    assert is_valid_grade(75.5) == False
    assert is_valid_grade("a") == False
    assert is_valid_grade(True) == False
    assert is_valid_grade(False) == False

def test_get_status_passing():
    assert get_status(60) == "Passed"
    assert get_status(75) == "Passed"
    assert get_status(100) == "Passed"

def test_get_status_failing():
    assert get_status(59) == "Failed"
    assert get_status(50) == "Failed"
    assert get_status(0) == "Failed"
