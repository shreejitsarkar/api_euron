from fastapi import FastAPI
from pydantic import BaseModel


class substractmodel(BaseModel):
    a:int
    b:int

app=FastAPI()

@app.get("/sjnj")
def add(a:int,b:int):
    return a+b

def substract(a:int,b:int):
    return a-b
@app.post("/substract")
def substract_number(model:substractmodel):
    return(substract(model.a,model.b))

print(add(3,4))