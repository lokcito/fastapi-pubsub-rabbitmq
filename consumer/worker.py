import pika
import json
from dotenv import load_dotenv
import os

load_dotenv()

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST")
RABBITMQ_USER = os.getenv("RABBITMQ_USER")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS")
RABBITMQ_VHOST = os.getenv("RABBITMQ_VHOST")
RABBITMQ_QUEUE = os.getenv("RABBITMQ_QUEUE", "test_queue")



def callback(ch, method, properties, body):
    data = json.loads(body)
    print("📩 Mensaje recibido:", data)

    # Si el procesamiento salió bien:
    ch.basic_ack(delivery_tag=method.delivery_tag)

def main():
    credentials = pika.PlainCredentials(RABBITMQ_USER, RABBITMQ_PASS)
    connection = pika.BlockingConnection(
        pika.ConnectionParameters(
            host=RABBITMQ_HOST,
            port=5672,
            virtual_host=RABBITMQ_VHOST,
            credentials=credentials
        )
    )

    channel = connection.channel()
    channel.queue_declare(queue=RABBITMQ_QUEUE, durable=True)

    print("Esperando mensajes... CTRL+C para salir.")
    channel.basic_qos(prefetch_count=1)  # evita que un solo worker reciba todo

    channel.basic_consume(
        queue=RABBITMQ_QUEUE,
        on_message_callback=callback
    )

    channel.start_consuming()

if __name__ == "__main__":
    main()

# python worker.py