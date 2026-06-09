from pydantic import BaseModel


class CreateUserRequest(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    password: str
    role: str

    model_config = {
        "json_schema_extra": {
            "example": {
                "username": "The username",
                "email": "The user's email",
                "first_name": "The user's first name",
                "last_name": "The user's last name",
                "password": "The user's hashed password",
                "role": "the user's role"
            }
        }
    }