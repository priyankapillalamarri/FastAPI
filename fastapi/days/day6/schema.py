from pydantic import BaseModel, Field, EmailStr, field_validator
from  uuid import UUID, uuid4
from typing import Annotated, Optional
from exceptions import ValidPasswordError

class CreateUserSchema(BaseModel):
    id : Annotated[UUID, Field(default_factory=uuid4)]
    name : Annotated[str, Field(min_length=4)]
    age : Annotated[int, Field(ge=18, le=50)]
    email : EmailStr
    alt_email : Optional[str] = None
    password : str
    confirm_pass : str

    @field_validator("password")
    @classmethod
    def validate(cls, password):
        if len(password) < 6:
            raise ValidPasswordError("passwored should contain atleast 6 character")

        if not any([True if char.isupper() else False for char in password]):
            raise ValidPasswordError("password should contain uppercase characters")

        if not any([True if char.islower() else False for char in password]):
            raise ValidPasswordError("password should contain lowercase characters")

        if not any([True if char.isdigit() else False for char in password]):
            raise ValidPasswordError("password should contain atleast one digit")

        if not any([True if not (char.isupper() or char.islower() or char.isdigit()) else False for char in password]):
            raise ValidPasswordError("password should contain atlease one special characters")

        return password