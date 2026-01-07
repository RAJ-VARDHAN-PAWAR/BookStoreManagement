from pydantic import BaseModel
from typing import Optional
class Book(BaseModel):
    id:int
    name:str
    author:str
    price:float
    stock:bool
    rating:Optional[float]=2