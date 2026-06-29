from fastapi import FastAPI
from pydantic import BaseModel

from auth import login

app = FastAPI()


class LoginModel(BaseModel):
    emp_no: int
    password: str


@app.get("/")
def home():

    return {
        "message": "Basma API Running"
    }


@app.post("/login")
def user_login(data: LoginModel):

    return login(data.emp_no, data.password)