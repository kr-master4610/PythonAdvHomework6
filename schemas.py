from pydantic import BaseModel, Field
from typing import Optional, List


# Базовая схема для категории
class CategoryBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)


class CategoryCreate(CategoryBase):
    pass


class CategoryResponse(CategoryBase):
    id: int

    class Config:
        from_attributes = True


# Базовая схема для вопроса
class QuestionBase(BaseModel):
    text: str = Field(..., min_length=5)
    answer: str = Field(..., min_length=1)


class QuestionCreate(QuestionBase):
    category_id: int


class QuestionResponse(QuestionBase):
    id: int
    category_id: int
    # По желанию можно включить саму категорию в ответ
    category: Optional[CategoryResponse] = None

    class Config:
        from_attributes = True