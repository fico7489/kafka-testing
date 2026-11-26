from flask import Flask, request
from confluent_kafka import Producer

app = Flask(__name__)
producer = Producer({"bootstrap.servers": "kafka:9092"})

@app.post("/events")
def event():
    producer.produce("airalo.nx-backend.sim.events", request.data)
    producer.flush()
    return "OK"

app.run(host="0.0.0.0", port=8080)