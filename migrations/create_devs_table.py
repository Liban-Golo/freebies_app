from sqlalchemy import Table, Column, Integer, String, MetaData

metadata = MetaData()

devs_table = Table(
    "devs",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("name", String)
)
