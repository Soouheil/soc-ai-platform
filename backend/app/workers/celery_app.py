from celery import Celery

celery_app = Celery(
    "soc_ai_worker",
    broker="redis://redis:6379/0",
    backend="redis://redis:6379/0",
    include=["app.workers.tasks"]
)

celery_app.conf.task_routes = {
    "app.workers.tasks.process_email_task": {"queue": "email_analysis"}
}

celery_app.conf.broker_connection_retry_on_startup = True
