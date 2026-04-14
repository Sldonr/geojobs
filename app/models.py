from sqlalchemy import Column, Integer, String, Float
from .database import Base

class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    company = Column(String)
    lat = Column(Float)
    lng = Column(Float)
    salary = Column(String)
