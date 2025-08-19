import math
from typing import Literal

def calculate_euroscore_ii(
    age: int,
    gender: Literal['male', 'female'],
    renal_impairment: Literal['normal', 'moderate', 'severe', 'dialysis'],
    extracardiac_arteriopathy: bool,
    poor_mobility: bool,
    previous_cardiac_surgery: bool,
    chronic_lung_disease: bool,
    active_endocarditis: bool,
    critical_preoperative_state: bool,
    diabetes_on_insulin: bool,
    nyha_class: Literal[1, 2, 3, 4],
    ccs_class_4_angina: bool,
    lvef: Literal['>50%', '31-50', '21-30', '20_or_less'],
    recent_mi: bool,
    pulmonary_hypertension: Literal['none', 'moderate', 'severe'],
    urgency: Literal['elective', 'urgent', 'emergency', 'salvage'],
    weight_of_intervention: Literal['isolated_CABG', 'other', 'complex'], # Simplified for now, needs more options
    thoracic_aorta_surgery: bool,
) -> float:
    # Input validation
    if not isinstance(age, int) or age <= 0:
        raise ValueError("Age must be a positive integer.")
    
    # EuroSCORE II accuracy diminishes for patients over 90 years old.
    # While not a hard limit for input, users should be aware of reduced reliability for ages > 70 and especially > 90.
    if age > 90:
        import warnings
        warnings.warn("EuroSCORE II accuracy diminishes for patients over 90 years old."
                      "Interpret results with caution.", UserWarning)
    if gender not in ['male', 'female']:
        raise ValueError("Gender must be 'male' or 'female'.")
    if renal_impairment not in ['normal', 'moderate', 'severe', 'dialysis']:
        raise ValueError("Renal impairment must be 'normal', 'moderate', 'severe', or 'dialysis'.")
    if nyha_class not in [1, 2, 3, 4]:
        raise ValueError("NYHA class must be 1, 2, 3, or 4.")
    if lvef not in ['>50%', '31-50', '21-30', '20_or_less']:
        raise ValueError("LVEF must be '>50%', '31-50', '21-30', or '20_or_less'.")
    if pulmonary_hypertension not in ['none', 'moderate', 'severe']:
        raise ValueError("Pulmonary hypertension must be 'none', 'moderate', or 'severe'.")
    if urgency not in ['elective', 'urgent', 'emergency', 'salvage']:
        raise ValueError("Urgency must be 'elective', 'urgent', 'emergency', or 'salvage'.")
    if weight_of_intervention not in ['isolated_CABG', 'other', 'complex']:
        raise ValueError("Weight of intervention must be 'isolated_CABG', 'other', or 'complex'.")

    # Coefficients from the EuroSCORE II model
    coefficients = {
        'age': 0.0285181,
        'gender_female': 0.2196434,
        'renal_impairment_moderate': 0.303553,
        'renal_impairment_severe': 0.8592256,
        'renal_impairment_dialysis': 0.6421508,
        'extracardiac_arteriopathy': 0.5360268,
        'poor_mobility': 0.1068899,
        'previous_cardiac_surgery': 1.1180807,
        'chronic_lung_disease': 0.1886564,
        'active_endocarditis': 0.6175132,
        'critical_preoperative_state': 0.9416928,
        'diabetes_on_insulin': 0.3542755,
        'nyha_class_ii': 0.1070545,
        'nyha_class_iii': 0.2958358,
        'nyha_class_iv': 0.5597929,
        'ccs_class_4_angina': 0.2223842,
        'lvef_31_50': 0.2073994,
        'lvef_21_30': 0.6548773, # Corrected coefficient
        'lvef_20_or_less': 0.9279768,
        'recent_mi': 0.1610986,
        'pulmonary_hypertension_moderate': 0.1983569,
        'pulmonary_hypertension_severe': 0.3700443,
        'urgency_urgent': 0.3174673,
        'urgency_emergency': 0.7001783,
        'urgency_salvage': 1.1601618,
        'weight_of_intervention_complex': 0.2818984,
        'thoracic_aorta_surgery': 0.2871191,
    }

    # Initialize the logistic regression sum with the constant
    logit = -5.324537

    # Add age contribution
    logit += coefficients['age'] * (age if age <= 60 else 1 + (age - 60))

    # Add gender contribution
    if gender == 'female':
        logit += coefficients['gender_female']

    # Add renal impairment contribution
    if renal_impairment == 'moderate':
        logit += coefficients['renal_impairment_moderate']
    elif renal_impairment == 'severe':
        logit += coefficients['renal_impairment_severe']
    elif renal_impairment == 'dialysis':
        logit += coefficients['renal_impairment_dialysis']

    # Add extracardiac arteriopathy contribution
    if extracardiac_arteriopathy:
        logit += coefficients['extracardiac_arteriopathy']

    # Add poor mobility contribution
    if poor_mobility:
        logit += coefficients['poor_mobility']

    # Add previous cardiac surgery contribution
    if previous_cardiac_surgery:
        logit += coefficients['previous_cardiac_surgery']

    # Add chronic lung disease contribution
    if chronic_lung_disease:
        logit += coefficients['chronic_lung_disease']

    # Add active endocarditis contribution
    if active_endocarditis:
        logit += coefficients['active_endocarditis']

    # Add critical preoperative state contribution
    if critical_preoperative_state:
        logit += coefficients['critical_preoperative_state']

    # Add diabetes on insulin contribution
    if diabetes_on_insulin:
        logit += coefficients['diabetes_on_insulin']

    # Add NYHA class contribution
    if nyha_class == 2:
        logit += coefficients['nyha_class_ii']
    elif nyha_class == 3:
        logit += coefficients['nyha_class_iii']
    elif nyha_class == 4:
        logit += coefficients['nyha_class_iv']

    # Add CCS class 4 angina contribution
    if ccs_class_4_angina:
        logit += coefficients['ccs_class_4_angina']

    # Add LVEF contribution
    if lvef == '31-50':
        logit += coefficients['lvef_31_50']
    elif lvef == '21-30':
        logit += coefficients['lvef_21_30']
    elif lvef == '20_or_less':
        logit += coefficients['lvef_20_or_less']

    # Add recent myocardial infarction contribution
    if recent_mi:
        logit += coefficients['recent_mi']

    # Add pulmonary hypertension contribution
    if pulmonary_hypertension == 'moderate':
        logit += coefficients['pulmonary_hypertension_moderate']
    elif pulmonary_hypertension == 'severe':
        logit += coefficients['pulmonary_hypertension_severe']

    # Add urgency contribution
    if urgency == 'urgent':
        logit += coefficients['urgency_urgent']
    elif urgency == 'emergency':
        logit += coefficients['urgency_emergency']
    elif urgency == 'salvage':
        logit += coefficients['urgency_salvage']

    # Add weight of intervention contribution
    if weight_of_intervention == 'complex':
        logit += coefficients['weight_of_intervention_complex']

    # Add thoracic aorta surgery contribution
    if thoracic_aorta_surgery:
        logit += coefficients['thoracic_aorta_surgery']

    # Calculate the probability of mortality
    probability = 1 / (1 + math.exp(-logit))

    return probability * 100  # Return as percentage
