# EuroSCORE II and ACEF Score Calculator

This package provides Python implementations for calculating the EuroSCORE II and ACEF (Age, Creatinine, and Ejection Fraction) scores, which are risk assessment tools used in cardiac surgery.

## Installation

To install the package, navigate to the project root directory and run:

```bash
pip install .
```

## Usage

### EuroSCORE II

```python
from euroscore_ii_package.euroscore_ii import calculate_euroscore_ii

score = calculate_euroscore_ii(
    age=65,
    gender='male',
    renal_impairment='normal',
    extracardiac_arteriopathy=False,
    poor_mobility=False,
    previous_cardiac_surgery=False,
    chronic_lung_disease=False,
    active_endocarditis=False,
    critical_preoperative_state=False,
    diabetes_on_insulin=False,
    nyha_class=2,
    ccs_class_4_angina=False,
    lvef='>50%',
    recent_mi=False,
    pulmonary_hypertension='none',
    urgency='elective',
    weight_of_intervention='isolated_CABG',
    thoracic_aorta_surgery=False,
)
print(f"EuroSCORE II: {score:.2f}%")
```

### ACEF Score

```python
from euroscore_ii_package.acef_score import calculate_acef_score

score = calculate_acef_score(age=60, lvef=60, creatinine=1.0)
print(f"ACEF Score: {score:.2f}")
```

### ACEF II Score

```python
from euroscore_ii_package.acef_ii import calculate_acef_ii_score

score_acef_ii = calculate_acef_ii_score(
    age=70,
    lvef=45,
    serum_creatinine=1.8,
    emergency_surgery=False,
    hematocrit=35
)
print(f"ACEF II Score: {score_acef_ii:.2f}")
```

## Running Tests

To run the tests for this package, ensure your virtual environment is activated and then run pytest:

```bash
source .venv/bin/activate
pytest
```
