# main.py
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel

app = FastAPI()


@app.get("/")
async def root():
    return FileResponse(path='index.html', media_type='text/html')

class CalculateInput(BaseModel):
  num1: int
  num2: int

@app.post("/calculate")
async def calculate(input: CalculateInput):
  result = input.num1 + input.num2
  return {"result":result}
