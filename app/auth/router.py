from fastapi import APIRouter , Depends
from sqlalchemy.orm import Session
from app.auth.dtos import UserLoginSchema , UserRegisterSchema
from app.auth.authcontroller import *
from app.utlis.db import get_db
from app.E_commerce.model import User
from app.utlis.helper import is_authenticated


auth_router = APIRouter(prefix="/auth")



@auth_router.post("/register")
def register(body: UserRegisterSchema, db: Session = Depends(get_db)):
    return register_user(body, db)


@auth_router.post("/login")
def login(body: UserLoginSchema, db: Session = Depends(get_db)):
    return login_user(body, db)


@auth_router.put("/update")
def update(body: UserRegisterSchema , user: User = Depends(is_authenticated) , db: Session = Depends(get_db)):
    return update_user(body, user, db)


@auth_router.delete("/delete")
def delete(user_id: int , user: User = Depends(is_authenticated) ,  db: Session = Depends(get_db)):
    return delete_user(user, db, user_id)


@auth_router.get("/profile")
def profile(user: User = Depends(is_authenticated) , db: Session = Depends(get_db)):
    return get_user_profile(user, db)