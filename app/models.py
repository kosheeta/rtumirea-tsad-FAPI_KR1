from pydantic import BaseModel, Field


class CalculateInput(BaseModel):
  num1: int
  num2: int


class User(BaseModel):
  id: int
  name: str
  age: int

class UserWithIsAdult(User):
  is_adult: bool


class Feedback(BaseModel):
  name: str = Field(..., min_length=2, max_length=50)
  message: str = Field(..., min_length=10, max_length=500)
