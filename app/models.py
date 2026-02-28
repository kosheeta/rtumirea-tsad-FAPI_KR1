from pydantic import BaseModel


class CalculateInput(BaseModel):
  num1: int
  num2: int


class User(BaseModel):
  id: int
  name: str
