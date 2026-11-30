from flask import Flask, request
from confluent_kafka import Producer

app = Flask(__name__)
producer = Producer({"bootstrap.servers": "kafka:9092"})

@app.post("/events")
def event():
    topic = request.args.get("topic", "airalo.nx-backend.sim.events")
    producer.produce(topic, request.data)
    producer.flush()
    return "OK"

app.run(host="0.0.0.0", port=8080)