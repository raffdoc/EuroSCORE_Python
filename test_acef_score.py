import pytest
from euroscore_ii_package.acef_score import calculate_acef_score

def test_acef_normal_case():
    assert abs(calculate_acef_score(60, 60, 1.0) - 1.0) < 0.001

def test_acef_high_creatinine():
    assert abs(calculate_acef_score(60, 60, 2.5) - 2.0) < 0.001

def test_acef_low_lvef():
    assert abs(calculate_acef_score(60, 30, 1.0) - 2.0) < 0.001

def test_acef_zero_lvef():
    with pytest.raises(ValueError):
        calculate_acef_score(60, 0, 1.0)

def test_acef_negative_lvef():
    with pytest.raises(ValueError):
        calculate_acef_score(60, -10, 1.0)

def test_acef_negative_age():
    with pytest.raises(ValueError):
        calculate_acef_score(-60, 60, 1.0)

def test_acef_negative_creatinine():
    with pytest.raises(ValueError):
        calculate_acef_score(60, 60, -1.0)
