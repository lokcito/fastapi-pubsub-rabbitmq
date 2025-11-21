# app/main.py
from tasks import heavy_task
from dramatiq import get_broker
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from dramatiq.results import Results
from dramatiq import Message
from dramatiq.results.errors import ResultMissing, ResultTimeout, ResultFailure
import tasks  # registra actor heavy_task

app = FastAPI(title="FastAPI + Dramatiq example")


@app.post("/process")
def process_task(n: int = 10000):
    """
    Envia una tarea al worker y retorna job_id.
    """
    # heavy_task es el actor importado desde tasks.py
    # Importación diferida para NO romper el startup
    message = heavy_task.send(n)

    return {"job": message.asdict()}


@app.get("/status/{job_id}")
def status(job_id: str):
    """
    Consulta si el resultado está listo (usando dramatiq.results.Result).
    """
    res = Results(job_id)
    try:
        ready = res.ready
        return {"job_id": job_id, "ready": ready}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/result")
def get_result(queue_name: str = "default", actor_name: str, job_id: str):
    try:
        message = Message(message_id=job_id, queue_name="default", actor_name="heavy_task",
                          args=[
                              5
                          ], kwargs={}, options={})
        broker = get_broker()
        backend = broker.get_results_backend()
        result = backend.get_result(message)
        return {"job_id": job_id, "status": "completed", "result": result}
    except ResultMissing:
        return {"job_id": job_id, "status": "pending"}
    except ResultFailure as e:
        raise HTTPException(
            status_code=500, detail=f"Tarea fallida: {e.orig_exc_msg}")
    except Exception as e:
        raise HTTPException(
            status_code=500, detail=f"Error inesperado: {str(e)}")
