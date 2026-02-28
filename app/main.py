from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.models import CalculateInput, User

app = FastAPI()


@app.get("/")
async def root():
    return FileResponse(path='public/index.html', media_type='text/html')


@app.post("/calculate")
async def calculate(input: CalculateInput):
  result = input.num1 + input.num2
  return {"result": result}


users = [
  User(id=1, name="Никита Кошеленко")
]

@app.get("/users")
async def get_users():
  return users
