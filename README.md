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

## nx-backend relay

`nx-relay` sends nx-backend's outbox (`nx_kafka_outbox`) to this Kafka. It mounts `../nx-backend`,
uses its `.env` for the database, and adds rdkafka on top of nx-backend's local app image
`nx-backend-app` (`nx-relay/Dockerfile`), so nx-backend must have been built with `./air` first.
Nothing in nx-backend is changed. It starts together with the rest on `docker compose up -d --build`.

```bash
docker compose logs -f nx-relay
```
