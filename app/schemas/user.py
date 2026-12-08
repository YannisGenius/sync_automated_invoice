from pydantic import BaseModel, ConfigDict, EmailStr, Field, field_validator


class UserRegistration(BaseModel):

    email: EmailStr
    password: str = Field(min_length=12, max_length=128)


    first_name: str = Field(
        min_length=1,
        max_length=100,
        pattern=r"^[A-Za-zÀ-ÖØ-öø-ÿ '-]+$"
    )

    last_name: str = Field(
        min_length=1,
        max_length=100,
        pattern=r"^[A-Za-zÀ-ÖØ-öø-ÿ '-]+$"
    )

    @field_validator("email", mode="before")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        return value.strip().lower()


    @field_validator("password", mode="before")
    @classmethod
    def validate_password(cls, value: str) -> str:

        special_character = "!@#$%^&*()-_=+[]{};:,.?/"

        if not isinstance(value, str):
            return value

        if not value.isascii():
            raise ValueError("Password must contain only ASCII characters.")

        if any(char.isspace() for char in value):
            raise ValueError("Password must not contain whitespace.")

        if not any("A" <= char <= "Z" for char in value):
            raise ValueError("Password must contain at least one uppercase letter.")

        if not any("0" <= char <= "9" for char in value):
            raise ValueError("Password must contain at least one number.")

        if not any(char in special_character for char in value):
            raise ValueError("Password must contain at least one special character.")

        return value




class UserResponse(BaseModel):
    message: str

