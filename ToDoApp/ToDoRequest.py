from pydantic import BaseModel, Field


class TodoRequest(BaseModel):
    title: str = Field(description="Title of task", min_length=3)
    description: str = Field(description="the description of the task", min_length=3, max_length=100)
    priority: int = Field(description="The importance of the task (Higher number is higher priority)", lt=6, gt=0)
    complete: bool = Field(description="Is the task complete", default=False)

    model_config = {
        "json_schema_extra": {
            "example": {
                "title": "A new Todo",
                "description": "A thing that needs doing",
                "priority": 3,
                "complete": False
            }
        }
    }