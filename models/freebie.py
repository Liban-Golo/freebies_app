from sqlalchemy import Column, Integer, String, ForeignKey
from models.base import Base

class Freebie(Base):
    __tablename__ = "freebies"

    id = Column(Integer, primary_key=True)
    item_name = Column(String)
    value = Column(Integer)
    dev_id = Column(Integer, ForeignKey("devs.id"))
    company_id = Column(Integer, ForeignKey("companies.id"))

    def print_details(self):
        return f"{self.dev.name} owns a {self.item_name} from {self.company.name}"
