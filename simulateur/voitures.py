import json
import random
import time

from confluent_kafka import Producer

producer = Producer({"bootstrap.servers": "localhost:9092"})

for numero in range(1, 11):
    mesure = {
        "voiture": random.randint(1, 5),
        "temperature": random.randint(80, 115)
    }

    producer.produce("mesures", json.dumps(mesure))
    print(f"Pose sur le tapis : {mesure}")
    time.sleep(1)

restants = producer.flush(10)
if restants == 0:
    print("Tout est arrive dans Kafka")
else:
    print(f"Probleme : {restants} messages pas envoyes")
