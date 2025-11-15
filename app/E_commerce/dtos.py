from pydantic import BaseModel
from typing import Literal


class Categoryschema(BaseModel):
    
    name : str


class ProductSchema(BaseModel):

    name : str
    desciption : str
    price : int
    in_stock: int
    cat_id: int
    image : str


class CartItemSchema(BaseModel):

    pro_id: int
    count: int
    pro_name : str
    pro_price : str


class AddressSchema(BaseModel):

    city: str
    state: str
    pincode: str
    fulladdress: str


class OrderSchema(BaseModel):

    pro_id: int
    count : int
    address : str
    total_price : int
    status : Literal["Order Placed" , "Order Pending" , "Order Cancel"]

    