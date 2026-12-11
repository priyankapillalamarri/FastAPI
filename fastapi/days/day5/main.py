from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class UserBaseMOdel(BaseModel):
    id : int
    name : str
    email : str
    password : str

@app.post("/user")
def create_user(user: UserBaseMOdel):
    return {"message": f"user {user.id} created successfully"}