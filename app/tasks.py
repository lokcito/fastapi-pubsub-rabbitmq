# app/tasks.py
import time
from dramatiq import actor
import broker  # <-- Importa para que los middlewares se carguen
import logging
log = logging.getLogger(__name__)

# NOTE: broker + middleware se configuran desde dramatiq_worker.py
@actor(store_results=True, time_limit=120000)
def heavy_task(n):
    """
    Simula trabajo costoso: suma de 0..n con sleep por lotes.
    Devuelve un dict con resultado y meta.
    """
    total = 0
    for i in range(n):
        log.info(f"Processing {i}")
        total += i
        if i % 1000 == 0:
            time.sleep(0.01)  # simula trabajo
    return {"n": n, "sum": total, "note": "completed"}