from fastapi import FastAPI
from fastapi.responses import FileResponse

import models
from models import UserWithAge, Feedback, FeedbackBasic

app = FastAPI()


# главная страница, возвращает json
@app.get("/")
def read_root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}


# отдаём html файл
@app.get("/html")
def get_html_page():
    return FileResponse("index.html")


# принимаем два числа и возвращаем сумму
@app.post("/calculate")
def calculate(num1: float, num2: float):
    return {"result": num1 + num2}


# данные пользователя
user_instance = models.User(name="Михаил Иванов", id=1)

@app.get("/users")
def get_user():
    return user_instance


# проверяем совершеннолетний или нет
@app.post("/user")
def check_adult(user: UserWithAge):
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": user.age >= 18,
    }


# список для хранения отзывов
feedbacks_basic: list[dict] = []

@app.post("/feedback-basic")
def submit_feedback_basic(feedback: FeedbackBasic):
    feedbacks_basic.append({"name": feedback.name, "message": feedback.message})
    return {"message": f"Feedback received. Thank you, {feedback.name}."}


# тут уже с валидацией
feedbacks: list[dict] = []

@app.post("/feedback")
def submit_feedback(feedback: Feedback):
    feedbacks.append({"name": feedback.name, "message": feedback.message})
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
