import logging
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine

from models import Base

load_dotenv()

url = os.getenv("DATABASE_URL", "sqlite:///app.db")

logging.basicConfig(level=logging.INFO)
logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)

engine = create_engine(url)
Base.metadata.create_all(engine)
