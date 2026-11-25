FROM python:3.12-slim

WORKDIR /app
RUN pip install flask confluent-kafka
COPY app.py .

CMD ["python", "app.py"]