# main.py

from fastapi import FastAPI, Body, HTTPException, status
from pydantic import BaseModel, Field
from datetime import datetime

# Import database collections and helper functions
from database import user_collection, water_data_collection, parse_id

# Import user-related functions and models
from users import get_password_hash, verify_password, UserSchema

app = FastAPI(title="Jal-Rakshak API")

# --- Pydantic Models for API Data ---

class WaterDataModel(BaseModel):
    location: str = Field(...)
    ph: float = Field(..., gt=0, lt=14)
    turbidity: float = Field(...)
    timestamp: datetime = Field(default_factory=datetime.utcnow)

# --- API Endpoints ---

# == User Authentication ==
@app.post("/register/", response_description="Register a new user 🔐", status_code=status.HTTP_201_CREATED)
async def register_user(user_data: UserSchema = Body(...)):
    if await user_collection.find_one({"username": user_data.username}):
        raise HTTPException(status_code=409, detail="Username already exists.")

    hashed_password = get_password_hash(user_data.password)
    user_object = {"username": user_data.username, "email": user_data.email, "hashed_password": hashed_password}
    await user_collection.insert_one(user_object)
    return {"message": "User registered successfully!"}

@app.post("/login/", response_description="User login 🔐")
async def login_user(username: str = Body(...), password: str = Body(...)):
    db_user = await user_collection.find_one({"username": username})
    if not db_user or not verify_password(password, db_user["hashed_password"]):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    # In a real app, you would return a JWT token here
    return {"message": f"Welcome back, {db_user['username']}!"}

# == Water Data ==
@app.post("/data/", response_description="Add new water quality data 💧", status_code=status.HTTP_201_CREATED)
async def add_water_data(data: WaterDataModel = Body(...)):
    new_data = await water_data_collection.insert_one(data.dict())
    created_data = await water_data_collection.find_one({"_id": new_data.inserted_id})
    return parse_id(created_data)

@app.get("/data/", response_description="List all water data 💧")
async def get_all_data():
    all_data = []
    async for data in water_data_collection.find():
        all_data.append(parse_id(data))
    return all_data