from pydantic import BaseModel
class MenuCreate(BaseModel):
    dish_code : str
    dish_name : str
    calorie_count : int
    price : float
    status : str
class MenuRespones(BaseModel):
    id : int
    dish_code : str
    dish_name : str
    calorie_count : int
    price : float
    status : str
