from fastapi import HTTPException  , status
from sqlalchemy.orm import Session
from app.E_commerce.dtos import Categoryschema , ProductSchema , CartItemSchema , AddressSchema , OrderSchema
from app.E_commerce.model import User , Product , Category , CartItem , Address , Order


# = = = = = = CATEGORY = = = = = #

def create_category(body:Categoryschema , db:Session , user:User):
    if not user.is_superuser:
        raise HTTPException(status_code=404 , detail="Only admin add category")
    category = Category(name=body.name,
                        user_id = user.id)
    db.add(category)
    db.commit()
    db.refresh(category)
    return category

def get_category(db:Session):
    category = db.query(Category).all()
    return {"categories" : category}

def update_category(cat_id: int , body:Categoryschema , db:Session , user:User):
    if not user.is_superuser:
        raise HTTPException(status_code=404 , detail="Only admin update category")
    category = db.query(Category).filter(Category.id == cat_id).first()
    if not category:
        raise HTTPException(status_code=404 , detail="category not found")
    category.name = body.name,
    category.user_id = user.id
    db.commit()
    db.refresh(category)

    return category

def delete_category(cat_id : int , db:Session , user:User):
    if not user.is_superuser:
        raise HTTPException(status_code=404 , detail="only admin delete category")
    category = db.query(Category).filter(Category.id == cat_id).first()
    if not category:
        raise HTTPException(status_code=404 , detail="category not found")
    db.delete(category)
    db.commit()
    return {"message" : "category deleted"}


# = = = = = = PRODUCT = = = = = #

def create_product(body:ProductSchema , db:Session , user:User):
    if not user.is_superuser and user.is_seller:
        raise HTTPException(status_code=404 , detail="Only admin or seller add product")
    
    existing_product = db.query(Product).filter(Product.name == body.name).first()
    if existing_product:
        raise HTTPException(status_code=409 , detail="Product name already exist")

    NewProduct = Product(name=body.name,
                      description = body.desciption,
                      price = body.price,
                      in_stock = body.in_stock,
                      cat_id = body.cat_id,
                      image = body.image,
                      user_id = user.id
                      )
    
    db.add(NewProduct)
    db.commit()
    db.refresh(NewProduct)

    return NewProduct

def get_product(db:Session , user:User):
    if not user:
        raise HTTPException(status_code=404 , detail="You are not authorized")
    
    product = db.query(Product).all()
    return {"products" : product}


def update_product(pro_id:int , body:ProductSchema , db:Session , user:User):
    Updateproduct = db.query(Product).filter(Product.id == pro_id).first()
    if not Updateproduct:
        raise HTTPException(status_code=404 , detail="product not found")
    if not user.is_superuser or Updateproduct.user_id == user.id:
        raise HTTPException(status_code=404 , detail="only admin update product")
    Updateproduct.name = body.name
    Updateproduct.description = body.desciption
    Updateproduct.price = body.price
    Updateproduct.in_stock = body.in_stock
    Updateproduct.cat_id = body.cat_id
    Updateproduct.image = body.image

    db.commit()
    db.refresh(Updateproduct)
    return {"status" : "updated successfully" , "product" : Updateproduct}



def delete_product(pro_id:int , db:Session , user:User):
    Deleteproduct = db.query(Product).filter(Product.id == pro_id).first()

    if not Deleteproduct:
         
         raise HTTPException(status_code=404 , detail="product not found")
    
    if not user.is_superuser or Deleteproduct.user_id == user.id:

        raise HTTPException(status_code=404 , detail="only admin delete product")
    
    db.delete(Deleteproduct)

    db.commit()

    return {"message" : "product delete"}



#= = = = = = ADDRESS = = = = #


def add_address(body:AddressSchema , db:Session , user:User):
    if not user.is_active:
        raise HTTPException(status_code=403 , detail="only active user add address")
    NewAddress = Address(user_id = user.id,
                     city = body.city,
                     state = body.state,
                     pincode = body.pincode,
                     fulladdress = body.fulladdress
                    )
    
    db.add(NewAddress)
    db.commit()
    db.refresh(NewAddress)
    return {"status" : "ok" , "message" : "Address Successfully" , "Address" : NewAddress}


def get_address(db:Session , user:User):
    if user.is_superuser:
        item = db.query(Address).all()
        return {"Items" : item}

    item = db.query(Address).filter(Address.user_id == user.id).all()
    return {"Address" : item}


def update_address(addre_id:int , body:AddressSchema , db:Session , user:User , user_id : int =None):
    if user.is_superuser:
        if not user_id:
            raise HTTPException(status_code=400 , detail="User Id must be required")
    Updateaddress = db.query(Address).filter(Address.id == addre_id , Address.user_id == user.id).first()
    if not Updateaddress:
        raise HTTPException(status_code=404 , detail="Address not found")
    
    Updateaddress.city = body.city
    Updateaddress.state = body.state
    Updateaddress.pincode = body.pincode
    Updateaddress.fulladdress = body.fulladdress

    db.commit()
    db.refresh(Updateaddress)
    return {"status" : "ok" , "message" : "Address Update Successfully" , "Updateaddress" : Updateaddress}


def delete_address(addre_id:int , db:Session , user:User):
    if user.is_superuser:
        Deleteaddress = db.query(Address).filter(Address.id == addre_id).first()
        if not Deleteaddress:
          raise HTTPException(status_code=404 , detail="address not found")
    
        db.delete(Deleteaddress)
        db.commit()

        return {"message" : "address deleted"}
    else:
        Deleteaddress = db.query(Address).filter(Address.user_id == user.id , Address.id == addre_id).first()
        if not Deleteaddress:
            raise HTTPException(status_code=404 , detail="Address not Found")
        db.delete(Deleteaddress)
        db.commit()

        return {"message" : "Address Deleted"}

# = = = = = = ADD TO CART = = = = = =#


def create_cartItem(body:CartItemSchema , db:Session , user:User):
    if not user.is_active:
        raise HTTPException(status_code=403 , detail={"Inactive User Can Not Add To Cart"})
    
    ProductCheck = db.query(Product).filter(Product.id == body.pro_id).first()
    if not ProductCheck:
        raise HTTPException(status_code=404 , detail={"Error" : "Product Not Found"})

    pro = db.query(Product).filter(Product.id == body.pro_id).first()
    if not pro:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="product not found")

    
    item = db.query(CartItem).filter(CartItem.user_id == user.id , CartItem.pro_id == body.pro_id).first()

    if item:
        item.count += body.count
        db.commit()
        db.refresh(item)
        subtotal = item.count * pro.price
        return {"status" : "ok" , "message" : "Quantity update in Cart"}

    newItem = CartItem(
        user_id=user.id,
        pro_id=body.pro_id,
        count=body.count,
        pro_name = body.pro_name,
        pro_price = body.pro_price
    )

    db.add(newItem)
    db.commit()
    db.refresh(newItem)

    return {"status" : "ok" , "message" : "yes"}



def get_cartItem(user:User, db:Session):
    if user.is_active and not user.is_active:
        items = db.query(CartItem).filter(CartItem.user_id == user.id).all()
        if not items:
            raise HTTPException(status_code=404 , detail="No Item Found")
        
        return {"item" : items}
    
    if user.is_superuser:
        items = db.query(CartItem).all()
        return {"item" : items}
    
    raise HTTPException(status_code=400 , detail= "You CAn Not Add cart Item")



def update_cartItem(pro_id:int,body:CartItemSchema,user:User,db:Session):
    if user.is_superuser:
        cart_item = db.query(CartItem).filter(CartItem.pro_id == pro_id).first()
        if not cart_item:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="cart item not found")
        
        product = db.query(Product).filter(Product.id == pro_id).first()
        if not product:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="product not found")
        
        if body.count == 0:
            db.delete(cart_item)
            db.commit()
            return {"status": "ok", "message": "cart item removed"}
        
        cart_item.count = body.count
        db.commit()
        db.refresh(cart_item)
        return {"status":"ok","message":"cartItem updated successfully","cartItem":cart_item}
    

    if not user.is_active and not user.is_seller:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Only active users can update cartItems")
    
    cart_item=db.query(CartItem).filter(CartItem.pro_id==pro_id,CartItem.user_id==user.id).first()
    if not cart_item:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="cart_item not found for this user")
    
    product=db.query(Product).filter(Product.id==pro_id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="product not found")
    
    if body.count==0:
        db.delete(cart_item)
        db.commit()
        return {"status": "ok", "message": "cart item removed"}
    
    else:
    
        cart_item.count=body.count

        db.commit()
        db.refresh(cart_item)

        return{"status":"ok","message":"cartItem updated succesfully","cartItem":cart_item}



def delete_cartItem(cart_id:int,user:User,db:Session):
    if user.is_superuser:
        deleteCart=db.query(CartItem).filter(CartItem.id==cart_id).first()
        if not deleteCart:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="cart not found")
        db.delete(deleteCart)
        db.commit()
        return {"status": "ok", "message": "cart deleted"}
    
    if user.is_active and not user.is_seller :
        deleteCart=db.query(CartItem).filter(CartItem.id==cart_id,CartItem.user_id==user.id).first()
        if not deleteCart:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="cart item found")
        
        db.delete(deleteCart)
        db.commit()
        return {"status": "ok", "message": "cart deleted"}
    
    raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="you cannot delete this cart item")
    

     
    