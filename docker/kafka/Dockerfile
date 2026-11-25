FROM apache/kafka:4.0.0

USER root
# Log dir must be owned by appuser, otherwise the named volume is created root-owned and Kafka can't write to it
RUN mkdir -p /tmp/kraft-combined-logs && chown appuser:appuser /tmp/kraft-combined-logs
USER appuser
