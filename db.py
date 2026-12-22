import logging
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

from models import Base

load_dotenv()

url = os.getenv("DATABASE_URL", "sqlite:///app.db")

logging.basicConfig(level=logging.INFO)
logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)

engine = create_engine(url)
try:
    Base.metadata.create_all(engine)
except OperationalError as err:
    logging.warning("Database unavailable at startup: %s", err)
