# airalo-kafka-testing

## Start

```bash
docker compose up -d --build
```

## Send event

```bash
curl -X POST http://localhost:8080/events -H 'Content-Type: application/json' -d '{"type":"test","message":"hello kafka"}'
```

Events go to `airalo.nx-backend.sim.events` by default. Pass `?topic=` to send to another topic:

```bash
curl -X POST 'http://localhost:8080/events?topic=airalo.nx-esim-management-platform.distribution.events' -H 'Content-Type: application/json' -d '{"event":"SimDisabledSuccess","iccid":"7100754138"}'
```

## Read events

```bash
docker compose exec kafka /opt/kafka/bin/kafka-console-consumer.sh --bootstrap-server kafka:9092 --topic airalo.nx-backend.sim.events --from-beginning
```

## Watch events live

```bash
docker compose exec kafka /opt/kafka/bin/kafka-console-consumer.sh --bootstrap-server kafka:9092 --topic airalo.nx-backend.sim.events
```
