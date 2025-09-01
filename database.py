from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
import urllib.parse
from sqlalchemy.orm import sessionmaker


password = urllib.parse.quote_plus("Dannykeyz23?")
SQLALCHEMY_DB_URL = f"mysql+pymysql://root:{password}@localhost:3306/fastapi-todo"

engine = create_engine(SQLALCHEMY_DB_URL, echo=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()