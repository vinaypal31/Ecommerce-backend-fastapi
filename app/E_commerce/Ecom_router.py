from fastapi import APIRouter , Depends , HTTPException
from sqlalchemy.orm import Session
from app.utlis.db import get_db
from app.E_commerce.controller import *
from app.E_commerce.dtos import ProductSchema , Categoryschema , CartItemSchema , OrderSchema , AddressSchema
from app.E_commerce.model import User
from app.utlis.helper import is_authenticated

ecom_router = APIRouter(prefix="/ecom")


#= = = = = = CATEGORY = = = = = #

@ecom_router.post("/category")
def CreateCategory(body:CartItemSchema  , db:Session=Depends(get_db) , user:User=Depends(is_authenticated)):
    return create_category(body , db , user)


@ecom_router.get("/category")
def GetCategory(db:Session=Depends(get_db) , user:User=Depends(is_authenticated)):
    return get_category(db , user)


@ecom_router.put("/category")
def UpdateCategory(cat_id: int , body:Categoryschema , db:Session=Depends(get_db) , user:User=Depends(get_db)):
    return update_category(cat_id , body , db , user)

@ecom_router.delete("/category")
def DeleteCategory(cat_id: int , db:Session=Depends(get_db) , user:User=Depends(is_authenticated)):
    return delete_category(cat_id , db , user)


# = = = = = = = PRODUCT = = = = = #

@ecom_router.post("/product")
def CreateProduct(body: ProductSchema , db:Session=Depends(get_db) , user:User=Depends(is_authenticated)):
    return delete_category(body , db ,user)

@ecom_router.get("/product")
def GetProduct(user:User=Depends(is_authenticated) , db:Session=Depends(get_db)):
    return get_product(user , db)

@ecom_router.put("/product")
def UpdateProduct(pro_id:int , body:ProductSchema , user:User=Depends(is_authenticated) , db:Session=Depends(get_db)):
    return update_product(pro_id , body , user , db)

@ecom_router.delete("/product")
def DeleteProduct(pro_id : int , db:Session=Depends(get_db) , user:User=Depends(is_authenticated)):
    return delete_product(pro_id , db ,user)



@ecom_router.post("/cart")
def createCart(body:CartItemSchema, user:User=Depends(is_authenticated), db:Session=Depends(get_db)):
    return create_cartItem(body, user, db)

@ecom_router.get("/cart")
def getCart(user:User=Depends(is_authenticated), db:Session=Depends(get_db)):
    return get_cartItem(user, db)

@ecom_router.put("/cart")
def updateCart(cart_id:int, body:CartItemSchema, user:User=Depends(is_authenticated), db:Session=Depends(get_db)):
    return update_cartItem(cart_id, body, user, db)

@ecom_router.delete("/cart")
def deleteCart(cart_id:int, user:User=Depends(is_authenticated), db:Session=Depends(get_db)):
    return delete_cartItem(cart_id, user, db)

