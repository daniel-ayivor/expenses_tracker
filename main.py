from fastapi import FastAPI
from database import Base, engine

app = FastAPI(title="To-Do Application")
print("Creating database tables...")

@app.on_event("startup")
def on_startup():
    return  Base.metadata.create_all(bind=engine)