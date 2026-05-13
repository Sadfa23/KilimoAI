from celery_app import celery_app
import logging

logger = logging.getLogger(__name__)

@celery_app.task(name="tasks.test_task")
def test_task(message: str):
    logger.info(f"Task received: {message}")
    print(f"✅ Test task executed with message: {message}")
    return {"status": "success", "message": message}


@celery_app.task(name="tasks.add")
def add(x: int, y: int):
    result = x + y
    print(f"✅ {x} + {y} = {result}")
    return result