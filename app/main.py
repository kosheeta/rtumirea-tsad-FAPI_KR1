from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse

from app.models import CalculateInput, Feedback, User, UserWithIsAdult

app = FastAPI()


@app.get("/")
async def root():
    return FileResponse(path='public/index.html', media_type='text/html')


@app.post("/calculate")
async def calculate(input: CalculateInput):
  result = input.num1 + input.num2
  return {"result": result}


users = [
  User(id=1, name="Никита Кошеленко", age=19)
]

@app.get("/users")
async def get_users():
  return users


@app.post("/user")
async def check_user_is_adult(user: User):
  return UserWithIsAdult(id=user.id, name=user.name, age=user.age, is_adult=user.age >= 18)


feedbacks: list[Feedback] = []

forbidden_words = ["кринж", "рофл", "вайб"]

@app.post("/feedback")
async def receive_feedback(feedback: Feedback):
  if any(fw in feedback.message for fw in forbidden_words):
    raise HTTPException(status_code=400, detail="Использование недопустимых слов")

  feedbacks.append(feedback)

  return {"message": f'Спасибо, {feedback.name}! Ваш отзыв сохранён.'}
