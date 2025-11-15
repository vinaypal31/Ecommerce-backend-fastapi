from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base , sessionmaker

db_url = "sqlite:///E-Commerce.db"

Base = declarative_base()

db_init = create_engine(db_url)

LocalSession = sessionmaker(bind=db_init)

def get_db():
    db = LocalSession()
    try:
        yield db
    finally:
        db.close()

        