import re
from pydantic import BaseModel, field_validator


# модель юзера
class User(BaseModel):
    name: str
    id: int


# юзер но с возрастом
class UserWithAge(BaseModel):
    name: str
    age: int


# отзыв
class FeedbackBasic(BaseModel):
    name: str
    message: str


# слова которые нельзя использовать в отзыве
BANNED_WORDS = ["кринж", "рофл", "вайб"]

class Feedback(BaseModel):
    name: str  # мин 2, макс 50
    message: str  # мин 10, макс 500

    @field_validator("name")
    @classmethod
    def validate_name(cls, v: str) -> str:
        if len(v) < 2:
            raise ValueError("String should have at least 2 characters")
        if len(v) > 50:
            raise ValueError("String should have at most 50 characters")
        return v

    @field_validator("message")
    @classmethod
    def validate_message(cls, v: str) -> str:
        if len(v) < 10:
            raise ValueError("String should have at least 10 characters")
        if len(v) > 500:
            raise ValueError("String should have at most 500 characters")
        # проверяем нет ли запрещённых слов
        v_lower = v.lower()
        for word in BANNED_WORDS:
            if re.search(rf"\b{re.escape(word)}", v_lower):
                raise ValueError("Использование недопустимых слов")
        return v
