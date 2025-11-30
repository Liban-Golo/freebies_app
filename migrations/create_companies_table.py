from sqlalchemy import Table, Column, Integer, String, MetaData

metadata = MetaData()

companies_table = Table(
    "companies",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String),
    Column("founding_year", Integer)
)
