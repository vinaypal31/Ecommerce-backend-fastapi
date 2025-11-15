from fastapi import Request , HTTPException , Depends , status
from passlib.context import CryptContext
import jwt
from sqlalchemy.orm import Session
from app.utlis.db import get_db
from app.E_commerce.model import User

SECRET_KEY="TYUIK345678DSVBN56789ODHSFGHJK890OJN"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")


def is_authenticated(req:Request , db:Session=Depends(get_db)):
    token = req.headers.get("authorization")
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail={"Error":"You Are Not Authorized"})
    
    token = token.split(" ")[-1]
    try:
        data = jwt.decode(token , SECRET_KEY , algorithms=ALGORITHM)
        print("Decoded JWT payload:" , data)
    except jwt.PyJWTError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED , detail={"Error" : "Ivalid Authorization"})
    
    username = data.get("username")
    if not username:
        raise HTTPException(status_code=401 , detail={"Error" : "You Are Not Authorized"})
    
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404 , detail={"User Not Found"})
    
    return user
     
    


