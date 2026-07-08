from database import *
from model import *
from Schema import *
from BTTH2.service2 import *
from fastapi import FastAPI,status,HTTPException,Depends
app = FastAPI()
Base.metadata.create_all(bind=engine)
@app.post('/Menu')
def Menu_create(new_dish:MenuCreate,db:Session=Depends(get_db)):
    new_dishe = Create_new_dish(new_dish=new_dish,db=db)
    return {'message':'Create new dish completed',
            'data':new_dishe}
@app.get('/Menu/Respone')
def Menu_repsone(db:Session=Depends(get_db)):
    list_dish = Respone_menu(db=db)
    return list_dish
@app.get('/Menu/{Item_id}')
def Dish_find_respone(Item_id:int,db:Session=Depends(get_db)):
    find_dishe = find_dish(Item_id=Item_id,db=db)
    if find_dishe:
        return {'message':'Id has found','data':find_dishe}
    return {'message':'Id not found'}
@app.put('/Menu/{Item_id}')
def Update_Dish(Item_id:int,Update_info:MenuCreate,db:Session=Depends(get_db)):
    update_dish = Update_dish(Item_id=Item_id,Update_info=Update_info,db=db)
    if update_dish == True:
        return {'message':'Update Completed','data':update_dish}
    return {'message':'Id not found'}
@app.delete('/Menu/{Item_id}')
def Delete_Dish(Item_id : int,db:Session=Depends(get_db)):
    find_dishe = Delete_dish(Item_id=Item_id,db=db)
    if find_dishe == True:
        return {'message':'Delete completed'}
    return {'message':'id not found'}