def calculate_acef_score(age: int, lvef: float, creatinine: float) -> float:
    """
    Calculate the ACEF score.

    Parameters:
    age (int): Age in years.
    lvef (float): Left Ventricular Ejection Fraction in percentage.
    creatinine (float): Serum creatinine level in mg/dL.

    Returns:
    float: ACEF score.
    """
    if not isinstance(age, int) or age <= 0:
        raise ValueError("Age must be a positive integer.")
    if not isinstance(lvef, (int, float)) or lvef <= 0:
        raise ValueError("Left Ventricular Ejection Fraction must be a positive number.")
    if not isinstance(creatinine, (int, float)) or creatinine < 0:
        raise ValueError("Creatinine must be a non-negative number.")

    acef_score = age / lvef
    if creatinine > 2.0:
        acef_score += 1
    return acef_score
