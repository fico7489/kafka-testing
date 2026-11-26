# airalo-kafka-testing

## Start

```bash
docker compose up -d --build
```

## Send event

```bash
curl -X POST http://localhost:8080/events -H 'Content-Type: application/json' -d '{"type":"test","message":"hello kafka"}'
```

## Read events

```bash
docker compose exec kafka /opt/kafka/bin/kafka-console-consumer.sh --bootstrap-server kafka:9092 --topic airalo.nx-backend.sim.events --from-beginning
```

## Watch events live

```bash
docker compose exec kafka /opt/kafka/bin/kafka-console-consumer.sh --bootstrap-server kafka:9092 --topic airalo.nx-backend.sim.events
```
