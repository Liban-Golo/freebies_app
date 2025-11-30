# create_tables.py

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# -----------------------------
# Setup Base and Engine
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "freebies.db")

Base = declarative_base()
engine = create_engine(f"sqlite:///{db_path}")
Session = sessionmaker(bind=engine)

# -----------------------------
# Import all models
# -----------------------------
# Make sure these files exist in models/ folder
from models.company import Company
from models.dev import Dev
from models.freebie import Freebie

# -----------------------------
# Create all tables
# -----------------------------
Base.metadata.create_all(engine)
print("Tables created successfully!")

# -----------------------------
# Optional: quick verification
# -----------------------------
# You can uncomment this to see the table names immediately in Python
# inspector = sqlalchemy.inspect(engine)
# print(inspector.get_table_names())
