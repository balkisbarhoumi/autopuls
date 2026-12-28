import joblib

ia = joblib.load("ia/modele.joblib")


def risque(temperature, montee):
    return ia.predict_proba([[temperature, montee]])[0][1]


def test_voiture_stable():
    assert risque(94, 0) < 0.5


def test_voiture_qui_chauffe():
    assert risque(94, 8) > 0.7
