from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# A simple Python dictionary acting as your database
houses_db = {
    1: {"id": 1, "location": "Downtown", "rooms": 3, "price": 350000},
    2: {"id": 2, "location": "Suburbs", "rooms": 4, "price": 280000}
}

# Tells FastAPI what data fields to expect and validate
class House(BaseModel):
    location: str
    rooms: int
    price: int

# [C]REATE - Add a new house
@app.post("/houses")
def create_house(house_data: House):
    # Auto-generate a new ID by adding 1 to the highest current ID
    new_id = max(houses_db.keys()) + 1
    
    houses_db[new_id] = {
        "id": new_id,
        "location": house_data.location,
        "rooms": house_data.rooms,
        "price": house_data.price
    }
    return houses_db[new_id]

# [U]PDATE - Edit an existing house's details
@app.put("/houses/{house_id}")
def update_house(house_id: int, updated_data: House):
    if house_id not in houses_db:
        raise HTTPException(status_code=404, detail="House record not found")
        
    houses_db[house_id] = {
        "id": house_id,
        "location": updated_data.location,
        "rooms": updated_data.rooms,
        "price": updated_data.price
    }
    return houses_db[house_id]

# [D]ELETE - Remove a house listing completely
@app.delete("/houses/{house_id}")
def delete_house(house_id: int):
    if house_id not in houses_db:
        raise HTTPException(status_code=404, detail="House record not found")
        
    del houses_db[house_id]
    return {"message": f"House {house_id} successfully deleted"}