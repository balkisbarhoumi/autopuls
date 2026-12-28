import json
from collections import defaultdict, deque

import joblib
from confluent_kafka import Consumer, Producer

ia = joblib.load("ia/modele.joblib")

consumer = Consumer({
    "bootstrap.servers": "localhost:9092",
    "group.id": "autopuls-ia",
    "auto.offset.reset": "latest",
})
consumer.subscribe(["mesures"])
producer = Producer({"bootstrap.servers": "localhost:9092"})

# Pour chaque voiture, on garde ses 10 dernieres temperatures
memoire = defaultdict(lambda: deque(maxlen=10))

print("L'IA surveille les voitures. Pour arreter : Ctrl + C")

try:
    while True:
        message = consumer.poll(1.0)
        if message is None:
            continue
        if message.error():
            print("Probleme Kafka :", message.error())
            continue

        mesure = json.loads(message.value())
        voiture = mesure["voiture"]
        temperatures = memoire[voiture]
        temperatures.append(mesure["temperature"])
        if len(temperatures) < 10:
            continue

        montee = temperatures[-1] - temperatures[0]
        risque = round(ia.predict_proba([[temperatures[-1], montee]])[0][1] * 100)

        producer.produce(
            "risques",
            json.dumps({"voiture": voiture, "risque": risque}),
            key=str(voiture),
        )
        producer.poll(0)

        signe = "  <-- ATTENTION" if risque >= 70 else ""
        print(f"Voiture {voiture} : {temperatures[-1]} degres, risque {risque}%{signe}")
except KeyboardInterrupt:
    print("IA arretee")
finally:
    consumer.close()
    producer.flush(10)
