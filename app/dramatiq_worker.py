# app/dramatiq_worker.py
import os
import dramatiq
from dramatiq.brokers.rabbitmq import RabbitmqBroker
from dramatiq.results import Results
from dramatiq.results.backends.redis import RedisBackend

import tasks  # <-- Importa para que los middlewares se carguen