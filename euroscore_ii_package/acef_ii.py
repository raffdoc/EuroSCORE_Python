def calculate_acef_ii_score(age: float, lvef: float, serum_creatinine: float, emergency_surgery: bool, hematocrit: float) -> float:
    """
    Calculate the ACEF II score for cardiac surgery risk assessment.

    Parameters:
    - age (float): Age in years.
    - lvef (float): Left Ventricular Ejection Fraction percentage.
    - serum_creatinine (float): Serum creatinine in mg/dL.
    - emergency_surgery (bool): True if the surgery is an emergency, False otherwise.
    - hematocrit (float): Hematocrit percentage.

    Returns:
    - float: ACEF II score.
    """
    if not isinstance(age, (int, float)) or age <= 0:
        raise ValueError("Age must be a positive number.")
    if not isinstance(lvef, (int, float)) or lvef <= 0:
        raise ValueError("LVEF must be greater than 0.")
    if not isinstance(serum_creatinine, (int, float)) or serum_creatinine < 0:
        raise ValueError("Serum creatinine must be a non-negative number.")
    if not isinstance(hematocrit, (int, float)) or not (0 <= hematocrit <= 100):
        raise ValueError("Hematocrit must be between 0 and 100.")

    # Base score
    acef_ii_score = age / lvef

    # Adjustments
    if serum_creatinine > 2.0:
        acef_ii_score += 2
    if emergency_surgery:
        acef_ii_score += 3
    if hematocrit < 36:
        anemia_adjustment = 0.2 * (36 - hematocrit)
        acef_ii_score += anemia_adjustment

    return acef_ii_score
