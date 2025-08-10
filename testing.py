from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

user_db={
    1:{"name":"Rhumeet","age":19},
    2:{"name":"sudhanshu","age":30},
    3:{"name":"Vani","age":24}
}

class User(BaseModel):     # Inheriting BaseModel to get all it's properties
    name:str
    age:int

@app.put("/user_db/data/v1/update/{user_id}")
def user_update(user_id:int,user_data:User):
    if user_id in user_db:
        user_db[user_id]=user_data.dict()
        return {"message":"User updted successfully","user":user_db[user_id]}
    else:
        return {"message":"user not found"}


@app.get('/user_db/data/v1/get')
def user_details_get():
    return user_db


@app.delete("/user_db/data/v1/delete/{user_id}")
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return {"message":"user record deleted"}
    else:
        return {"message":"user not found"}