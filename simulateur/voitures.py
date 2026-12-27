import random
import time

for mesure in range(1, 11):
    voiture = random.randint(1, 5)
    temperature = random.randint(80, 115)

    if temperature >= 110:
        etat = "ROUGE"
    elif temperature >= 100:
        etat = "ORANGE"
    else:
        etat = "VERT"

    print(f"Voiture {voiture} : {temperature} degres -> {etat}")
    time.sleep(1)
