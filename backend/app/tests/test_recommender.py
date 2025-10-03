from app.services.recommendations.recommender import generate_recommendations

def test_generate_recommendations():
    lab_values = {"glucose": 140, "hba1c": 6.5}
    recs = generate_recommendations(lab_values)
    assert recs["glucose"]["status"] == "High"
    assert recs["hba1c"]["status"] == "High"
