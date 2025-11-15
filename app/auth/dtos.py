from pydantic import BaseModel

class UserRegisterSchema(BaseModel):

    name : str
    email : str
    mobile : str
    username : str
    password : str
    is_superuser:bool=False
    is_active:bool=True
    is_seller:bool=False

class UserLoginSchema(BaseModel):

    username : str
    password : str 