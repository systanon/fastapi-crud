from fastapi import FastAPI, Body
from pydantic import BaseModel, Field
import random
import time

class CarCreateDTO (BaseModel):
    brand: str = Field(..., min_length=3,max_length=30)
    model: str = Field(...,  min_length=3,max_length=30)
    year: str = Field(...,  min_length=4, max_length=4)

class Car(CarCreateDTO):
    id: int    

cars = [
    {"id": 1, "brand": "Toyota", "model": "Corolla", "year": 2012},
    {"id": 2, "brand": "Ford", "model": "Focus", "year": 2018},
    {"id": 3, "brand": "Tesla", "model": "Model 3", "year": 2021},
    {"id": 4, "brand": "Volkswagen", "model": "Golf", "year": 2015},
    {"id": 5, "brand": "BMW", "model": "320i", "year": 2019}
]

app = FastAPI()

def generateId():
    timestamp = int(time.time() * 1000)
    rand_part = random.randint(100, 999)
    return f"{str(timestamp)[-5:]}{rand_part}"



@app.get("/cars")
def getAll():    
    return {"msg":  cars}


@app.get("/cars/{id}")
def getOne(id: int):
    for car in cars:
        if car["id"] == id:
            return {"msg":  car}
        return {"error": "Not found"}
    
@app.post("/cars/new-car")
async def create(car: CarCreateDTO = Body(embed=True)):
    new_car = Car(
        id = generateId(),
        brand = car.brand,
        model = car.model,
        year = car.year
    ) 
    return {"msg": new_car}


@app.delete("/cars/delete/{id}")
async def remove(id: int):
    new_car = [car for car in cars if car["id"] != id] 
    return {"msg": new_car}