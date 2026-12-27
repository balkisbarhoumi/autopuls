import json
import random
import time

from confluent_kafka import Producer

producer = Producer({"bootstrap.servers": "localhost:9092"})

# Au depart, les 5 voitures sont a 88 degres
temperatures = {1: 88, 2: 88, 3: 88, 4: 88, 5: 88}
malade = random.randint(1, 5)

print(f"La voiture {malade} a un probleme de moteur")
print("Pour arreter : Ctrl + C")

try:
    while True:
        for voiture in temperatures:
            if voiture == malade:
                # Le moteur malade chauffe petit a petit
                temperatures[voiture] += random.randint(0, 2)
            else:
                # Un moteur normal reste entre 84 et 94
                nouvelle = temperatures[voiture] + random.randint(-1, 1)
                temperatures[voiture] = max(84, min(94, nouvelle))

            mesure = {"voiture": voiture, "temperature": temperatures[voiture]}
            producer.produce("mesures", json.dumps(mesure), key=str(voiture))

        producer.poll(0)
        print(temperatures)

        if temperatures[malade] >= 118:
            print(f"Voiture {malade} : au garage, elle est reparee")
            temperatures[malade] = 88
            malade = random.randint(1, 5)
            print(f"Maintenant, la voiture {malade} a un probleme")

        time.sleep(1)
except KeyboardInterrupt:
    producer.flush(10)
    print("Simulateur arrete")
