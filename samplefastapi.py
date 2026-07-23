from typing import Union
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

# Initialize the application
app = FastAPI(
    title="Inventory API",
    description="A sample FastAPI application with basic CRUD principles.",
    version="1.0.0"
)

# Define data validation schemas using Pydantic
class Item(BaseModel):
    name: str
    price: float
    description: Union[str, None] = None
    on_sale: bool = False

# Simulating a local database
fake_db = {
    1: {"name": "Wireless Mouse", "price": 29.99, "description": "Ergonomic mouse", "on_sale": True},
    2: {"name": "Mechanical Keyboard", "price": 89.99, "description": "RGB backlight", "on_sale": False}
}

# Root endpoint (GET)
@app.get("/", tags=["General"])
def read_root():
    return {"message": "Welcome to the Inventory API!"}

# Path and Query Parameter endpoint (GET)
@app.get("/items/{item_id}", response_model=Item, tags=["Items"])
def read_item(item_id: int, include_discount: bool = False):
    if item_id not in fake_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Item with ID {item_id} does not exist."
        )
    
    item_data = fake_db[item_id]
    
    # Example logic using query string parameter
    if include_discount and item_data["on_sale"]:
        item_data = item_data.copy()
        item_data["price"] = round(item_data["price"] * 0.9, 2)
        
    return item_data

# Request Body validation endpoint (POST)
@app.post("/items/", status_code=status.HTTP_201_CREATED, tags=["Items"])
def create_item(item: Item):
    new_id = max(fake_db.keys()) + 1 if fake_db else 1
    fake_db[new_id] = item.model_dump()
    return {"id": new_id, **fake_db[new_id]}