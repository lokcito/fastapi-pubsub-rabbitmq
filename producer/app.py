from fastapi import FastAPI
import pika, ssl
import json
from dotenv import load_dotenv
import os

load_dotenv()
RABBITMQ_HOST = os.getenv("RABBITMQ_HOST")
RABBITMQ_USER = os.getenv("RABBITMQ_USER")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS")
RABBITMQ_VHOST = os.getenv("RABBITMQ_VHOST")
RABBITMQ_QUEUE = os.getenv("RABBITMQ_QUEUE", "test_queue")

print(RABBITMQ_HOST, RABBITMQ_USER, RABBITMQ_PASS, RABBITMQ_QUEUE, RABBITMQ_VHOST)
app = FastAPI()


def get_connection():
    context = ssl.create_default_context(cafile=None)
    credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=RABBITMQ_HOST,
            port=5672,
            virtual_host=RABBITMQ_VHOST,
            credentials=credentials
        )
    )
    return connection


@app.post("/send")
def send_message(message: dict):
    connection = get_connection()
    channel = connection.channel()

    channel.queue_declare(queue=RABBITMQ_QUEUE, durable=True)

    channel.basic_publish(
        exchange="",
        routing_key=RABBITMQ_QUEUE,
        body=json.dumps(message),
        properties=pika.BasicProperties(delivery_mode=2),  # persistente
    )

    connection.close()
    return {"status": "sent", "message": message}


# uvicorn producer:app --reload
