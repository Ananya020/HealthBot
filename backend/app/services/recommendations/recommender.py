from app.services.recommendations.kb_loader import load_kb

kb = load_kb()

def generate_recommendations(lab_values: dict) -> dict:
    """
    Input: {lab_name: value}
    Output: {lab_name: {value, status, recommendation, unit}}
    """
    recommendations = {}

    for lab, value in lab_values.items():
        if lab not in kb:
            recommendations[lab] = {"value": value, "status": "Unknown", "recommendation": "No info available."}
            continue

        info = kb[lab]
        low, high = info["normal_range"]
        advice = info.get("advice", {})
        unit = info.get("unit", "")

        if value < low:
            status = "Low"
            rec = advice.get("low", "")
        elif value > high:
            status = "High"
            rec = advice.get("high", "")
        else:
            status = "Normal"
            rec = advice.get("normal", "")

        recommendations[lab] = {
            "value": value,
            "status": status,
            "recommendation": rec,
            "unit": unit
        }

    return recommendations
