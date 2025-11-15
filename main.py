from fastapi import FastAPI
from app.utlis.db import Base , db_init
from app.E_commerce.model import User , Category , CartItem , Address , Product , Order
from app.auth.router import auth_router
from app.E_commerce.Ecom_router import  ecom_router

app = FastAPI()

Base.metadata.create_all(bind=db_init)

app.include_router(auth_router)
app.include_router(ecom_router)



@app.get("/")
def home():
    return {"message" : "E-commerce API Running . "}