# To run

```bash
cd app
```

```bash
REDIS_URL=redis://user:pass@host.com:15924/0 RABBITMQ_URL=amqps://user:pass@host.com/vhost uvicorn main:app --host 0.0.0.0 --port 8000 --workers 1
```

```bash
REDIS_URL=redis://user:pass@host.com:15924/0 RABBITMQ_URL=amqps://user:pass@host.com/vhost dramatiq dramatiq_worker --processes 1 --threads 1
```
