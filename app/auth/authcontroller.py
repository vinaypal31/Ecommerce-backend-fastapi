from fastapi import  HTTPException , Depends , status
from passlib.context import CryptContext
import jwt
from sqlalchemy.orm import Session
from app.auth.dtos import UserRegisterSchema , UserLoginSchema
from app.E_commerce.model import User , Category , CartItem , Order
from datetime import datetime , timedelta , timezone

pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")


def get_password_hassed(password):
    return pwd_context.hash(password)


# = = = = = = REGISTER USER = = = = = =#

def register_user(body : UserRegisterSchema , db:Session):
    Reg_user = db.query(User).filter(User.username == body.username).first()
    if Reg_user:
        raise HTTPException(status_code=409 , detail="User Already Exists For This Username")
    
    hp = get_password_hassed(body.password)
    
    NewUser = User(
        name = body.name, 
        email = body.email,
        mobile = body.mobile,
        username = body.username,
        hass_password = hp,
        is_superuser = body.is_superuser,
        is_active = body.is_active,
        is_seller = body.is_seller       
    )
    db.add(NewUser)
    db.commit()
    db.refresh(NewUser)

    return {"status" : "ok" , "user" : NewUser}


# = = = = = = = LOGIN USER = = = = = = = #

SECRET_KEY="TYUIK345678DSVBN56789ODHSFGHJK890OJN"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=30

def verify_password(plain_password , hassed_password):
    return pwd_context.verify(plain_password , hassed_password)


def get_user_by_username(username:str , db:Session):
    user = db.query(User).filter(User.username == username).first()
    if not user:
        raise HTTPException(status_code=404 , detail="user not found")
    
    return user


def login_user(body:UserLoginSchema , db:Session):
    current_user = get_user_by_username(body.username , db)
    if not current_user:
        raise HTTPException(status_code=404 , detail="User Not Found For This username")
    
    verify_pass = verify_password(body.password , current_user.hass_password)
    if not verify_pass:
        raise HTTPException(status_code=404 , detail="Password Not Found")
    

    expire = datetime.now(timezone.utc)+timedelta(minutes=30)

    token = jwt.encode({"username": current_user.username, "exp" : expire}, SECRET_KEY , algorithm=ALGORITHM)
    return {"token": token , "message": "You Login Successfull"}


# = = = = = = = = UPDATE USER = = = = = = = #


def update_user(body:UserRegisterSchema , user:User , db:Session):
    upuser = db.query(User).filter(User.id == user.id).first()
    if not upuser:
        raise HTTPException(status_code=404 , detail="User Not Found")
    if not user.is_superuser and user.is_seller and user.is_active:
        raise HTTPException(status_code=404 , detail="Only Adim Update User")
    upuser.name = body.name
    upuser.email = body.email
    upuser.username = body.username
    upuser.mobile = body.mobile
    upuser.hass_password = pwd_context.hash(body.password)
    upuser.is_superuser = body.is_superuser
    upuser.is_active = body.is_active
    upuser.is_seller = body.is_seller

    db.commit()
    db.refresh(upuser)

    return {"status" : "ok" , "user" : upuser}


def delete_user(user:User , db:Session , user_id:int=None):
    deleteuser = db.query(User).filter(User.id == user_id).first()
    if not deleteuser:
        raise HTTPException(status_code=404 , detail="User not Found")
    if deleteuser.is_superuser:
        db.delete(deleteuser)
        db.commit()
        return {"status" : "ok" , "message" : "User delete Successfully"}
    if deleteuser.is_seller and deleteuser.is_active:
        if deleteuser.id != user_id:
            raise HTTPException(status_code=403 , detail="Seller delete own")
        db.delete(deleteuser)
        db.commit()

        return {"status" : "ok" , "message" : "User delete successfully"}
    raise HTTPException(status_code=403 , detail="do not delete user")


# = = = = = = = USER PROFILE SELLER / NORMAL USER = = = = = = #

def get_user_profile(user:User , db:Session):
    if user.is_superuser:   
         return {
              "user": {
                    "id": user.id,
                    "name": user.name,
                    "username": user.username,
                    "mobile": user.mobile,
                    "email": user.email,
                    "is_seller": user.is_seller,
                    "is_active": user.is_active,
                    "is_superuser": user.is_superuser
              }
         }
    

    elif user.is_seller:    
         category = db.query(Category).filter(Category.user_id == user.id).all()
         return {
               "user": {
                    "id": user.id,
                    "name": user.name,
                    "username": user.username,
                    "mobile": user.mobile,
                    "email": user.email,
                    "is_seller": user.is_seller,
                    "is_active": user.is_active
               },
               "category": category
         }
    
    elif user.is_active and not user.is_seller:   
         cart_Item = db.query(CartItem).filter(CartItem.user_id == user.id).all()
         ordered_Item = db.query(Order).filter(Order.user_id == user.id).all()

         return {
              "user": {
                  "id": user.id,
                  "name": user.name,
                  "username": user.username,
                  "mobile": user.mobile,
                  "email": user.email,
                  "is_active": user.is_active
              },
              "cart_Item": cart_Item,
              "ordered_Item": ordered_Item
         }
    
    else:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="you are unauthorized"
        )

    
    



