from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

Base = declarative_base()
engine = create_engine("sqlite:///freebies.db")
Session = sessionmaker(bind=engine)

# Import your models (VERY IMPORTANT)
from models import *     # <-- This registers your tables

# Create all tables
Base.metadata.create_all(engine)
