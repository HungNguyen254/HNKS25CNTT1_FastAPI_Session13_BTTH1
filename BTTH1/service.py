from BTTH1.Schema import *
from sqlalchemy.orm import Session
from model import *
from database import *
def Create_new_dish(new_dish : MenuCreate,db:Session):
    new_dishe = MenuItem(
        dish_code = new_dish.dish_code,
        dish_name = new_dish.dish_name,
        calorie_count = new_dish.calorie_count,
        price = new_dish.price,
        status = new_dish.status
    )
    db.add(new_dishe)
    db.commit()
    db.refresh(new_dishe)
    return new_dishe
def Respone_menu(db:Session):
    list_dish = db.query(MenuItem).all()
    return list_dish
def find_dish(Item_id:int,db:Session):
    find_dishe = db.query(MenuItem).filter(MenuItem.id == Item_id).first()
    if find_dishe:
        return find_dishe
    return {'message':'Id not found'} 
def Update_dish(Item_id:int,Update_info:MenuCreate,db:Session):
    find_dishe = db.query(MenuItem).filter(MenuItem.id == Item_id).first()
    if find_dishe:
        find_dishe.dish_code = Update_info.dish_code
        find_dishe.dish_name = Update_info.dish_name
        find_dishe.calorie_count = Update_info.calorie_count
        find_dishe.price = Update_info.price
        find_dishe.status = Update_info.status
        db.commit()
        db.refresh(find_dishe)
        return True
    return False
def Delete_dish(Item_id : int,db:Session):
    find_dishe = db.query(MenuItem).filter(MenuItem.id == Item_id).first()
    if find_dishe:
        db.delete(find_dishe)
        return True
    return False