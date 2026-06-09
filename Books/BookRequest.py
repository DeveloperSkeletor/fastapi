from pydantic import Field, BaseModel
from typing import Optional

class BookRequest(BaseModel):
    id: Optional[int] = Field(description='ID is not needed on create', default=None)
    title: str = Field(min_length=3)
    author: str = Field(min_length=1)
    description: str = Field(min_length=1, max_length=100)
    publish_date: int = Field(gt=1600, lt=2999)
    rating: int = Field(gt=0, lt=6)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "a new book",
                "author": "codingwithroby",
                "description": "A new book",
                "publish_date": 2000,
                "rating": 5
            }
        }
    }