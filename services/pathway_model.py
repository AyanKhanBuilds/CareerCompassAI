def analyze_skill_gap(cgpa, target_role):
    """
    Evaluates student metrics and returns success probability and next steps.
    """
    try:
        cgpa = float(cgpa)
    except ValueError:
        cgpa = 0.0
    
    # Logic branch 1: CGPA evaluation
    if cgpa >= 8.0:
        probability = 85
        status = "Strong Candidate"
    elif cgpa >= 7.0:
        probability = 65
        status = "On Track"
    else:
        probability = 40
        status = "Action Required"

    # Logic branch 2: Role-specific action plans
    role_plans = {
        "frontend": "Master JavaScript frameworks and build responsive UI projects.",
        "backend": "Build a modular REST API with Flask and integrate SQL.",
        "data": "Complete a predictive modeling project using Scikit-Learn."
    }

    action_plan = role_plans.get(target_role, "Focus on core CS fundamentals.")

    return {
        "status": status,
        "probability": probability,
        "action_plan": action_plan
    }