import pytest
from euroscore_ii_package.acef_ii import calculate_acef_ii_score

def test_acef_ii_normal_case():
    # Example from documentation or typical scenario
    assert abs(calculate_acef_ii_score(age=60, lvef=50, serum_creatinine=1.0, emergency_surgery=False, hematocrit=40) - (60/50)) < 0.001

def test_acef_ii_high_creatinine_emergency():
    # High creatinine and emergency surgery
    expected_score = (70/40) + 2 + 3  # Age/LVEF + Creatinine adjustment + Emergency adjustment
    assert abs(calculate_acef_ii_score(age=70, lvef=40, serum_creatinine=2.5, emergency_surgery=True, hematocrit=38) - expected_score) < 0.001

def test_acef_ii_anemia_adjustment():
    # Anemia adjustment (hematocrit < 36)
    expected_score = (50/60) + (0.2 * (36 - 30)) # Age/LVEF + Anemia adjustment
    assert abs(calculate_acef_ii_score(age=50, lvef=60, serum_creatinine=1.5, emergency_surgery=False, hematocrit=30) - expected_score) < 0.001

def test_acef_ii_all_adjustments():
    # All adjustments applied
    expected_score = (85/25) + 2 + 3 + (0.2 * (36 - 28))
    assert abs(calculate_acef_ii_score(age=85, lvef=25, serum_creatinine=3.0, emergency_surgery=True, hematocrit=28) - expected_score) < 0.001

def test_acef_ii_zero_lvef():
    with pytest.raises(ValueError):
        calculate_acef_ii_score(age=60, lvef=0, serum_creatinine=1.0, emergency_surgery=False, hematocrit=40)

def test_acef_ii_negative_age():
    with pytest.raises(ValueError):
        calculate_acef_ii_score(age=-60, lvef=50, serum_creatinine=1.0, emergency_surgery=False, hematocrit=40)

def test_acef_ii_invalid_hematocrit():
    with pytest.raises(ValueError):
        calculate_acef_ii_score(age=60, lvef=50, serum_creatinine=1.0, emergency_surgery=False, hematocrit=101)
    with pytest.raises(ValueError):
        calculate_acef_ii_score(age=60, lvef=50, serum_creatinine=1.0, emergency_surgery=False, hematocrit=-5)
