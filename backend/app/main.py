import time

from fastapi import FastAPI
from sqlalchemy.exc import OperationalError

from app.api.routes import router
from app.core.database import Base, engine
from app.models import SubmittedEmail, AnalysisJob

app = FastAPI(
    title="SOC AI Platform",
    version="0.1.0",
    description="AI-enhanced malicious email analysis platform"
)


@app.on_event("startup")
def startup():
    for attempt in range(10):
        try:
            Base.metadata.create_all(bind=engine)
            print("Database connected and tables created.")
            break
        except OperationalError as e:
            print(f"Database not ready yet (attempt {attempt + 1}/10): {e}")
            time.sleep(3)
    else:
        raise RuntimeError("Could not connect to PostgreSQL after multiple attempts.")


app.include_router(router)
