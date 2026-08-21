from pydantic import BaseModel

class DishQuerySchema(BaseModel):
    dish_id: int