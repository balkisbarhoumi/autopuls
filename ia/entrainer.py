import random

import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split


def inventer_voiture(malade):
    """Invente les 10 dernieres temperatures d'une voiture."""
    temperature = random.randint(84, 94)
    mesures = []
    secondes_malade = random.randint(3, 10) if malade else 0

    for seconde in range(10):
        if seconde >= 10 - secondes_malade:
            temperature += random.randint(0, 2)
        else:
            temperature = max(84, min(94, temperature + random.randint(-1, 1)))
        mesures.append(temperature)
    return mesures


def resumer(mesures):
    """Garde 2 indices : la temperature actuelle et la montee."""
    return [mesures[-1], mesures[-1] - mesures[0]]


# 1. On fabrique 4000 exemples : une moitie saine, une moitie malade
exemples = []
reponses = []
for numero in range(4000):
    malade = numero % 2
    exemples.append(resumer(inventer_voiture(malade)))
    reponses.append(malade)

# 2. On en cache 1000 pour l'examen
x_cours, x_examen, y_cours, y_examen = train_test_split(
    exemples, reponses, test_size=1000, stratify=reponses, random_state=1
)

# 3. L'IA etudie les 3000 autres
ia = RandomForestClassifier(n_estimators=100, min_samples_leaf=20, random_state=1)
ia.fit(x_cours, y_cours)

# 4. Elle passe l'examen
predictions = ia.predict(x_examen)
trouvees = sum(1 for p, y in zip(predictions, y_examen) if y == 1 and p == 1)
fausses = sum(1 for p, y in zip(predictions, y_examen) if y == 0 and p == 1)
print(f"Voitures malades trouvees : {trouvees} sur {sum(y_examen)}")
print(f"Fausses alertes : {fausses} sur {len(y_examen) - sum(y_examen)}")

# 5. Deux voitures a 94 degres, mais une seule est malade
stable = [94, 93, 94, 94, 93, 94, 93, 94, 94, 94]
monte = [86, 86, 87, 88, 89, 90, 91, 92, 93, 94]
for nom, mesures in [("stable", stable), ("qui monte", monte)]:
    risque = ia.predict_proba([resumer(mesures)])[0][1]
    print(f"Voiture {nom} a 94 degres : risque {risque:.0%}")

joblib.dump(ia, "ia/modele.joblib")
print("L'IA est enregistree dans ia/modele.joblib")
