from pydantic import BaseModel

class productScehma(BaseModel):
    id:int
    name:str
    price:str