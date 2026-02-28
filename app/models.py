from pydantic import BaseModel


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
  name: str
  message: str
