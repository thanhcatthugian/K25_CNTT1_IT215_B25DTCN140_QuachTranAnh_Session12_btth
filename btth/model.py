from database import Base
from sqlalchemy import Column,Integer,String

class Documents(Base):
    __tablename__ = "documents_db"

    id = Column(Integer,primary_key=True,autoincrement=True)
    title = Column(String(50),nullable=False)
    link = Column(String(255),nullable=False,unique=True)
    category = Column(String(50),nullable=False)

    

