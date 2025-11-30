from sqlalchemy import Table, Column, Integer, String, ForeignKey, MetaData

metadata = MetaData()

freebies_table = Table(
    "freebies",
    metadata,
    Column("id", Integer, primary_key=True),
    Column("item_name", String),
    Column("value", Integer),
    Column("dev_id", Integer, ForeignKey("devs.id")),
    Column("company_id", Integer, ForeignKey("companies.id"))
)
