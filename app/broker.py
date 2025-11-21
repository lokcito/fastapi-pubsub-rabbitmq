# broker.py
import dramatiq
from dramatiq.brokers.rabbitmq import RabbitmqBroker
from dramatiq.results import Results
from dramatiq.results.backends.redis import RedisBackend
from dramatiq.middleware import TimeLimit, Retries
import os

# Backend de resultados
result_backend = RedisBackend(url=os.environ.get("REDIS_URL", "redis://redis:6379/0"))

# Broker RabbitMQ
broker = RabbitmqBroker(
    url=os.environ.get("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672")
)

# Registramos middlewares
broker.add_middleware(Results(backend=result_backend))
broker.add_middleware(TimeLimit())
broker.add_middleware(Retries())

# Registrar como broker global
dramatiq.set_broker(broker)
