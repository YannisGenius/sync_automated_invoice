
from fastapi import APIRouter

from app.schemas.user import UserRegistration, UserResponse
from app.services.user import create_pending_user


router = APIRouter()


@router.get("/")
def root() -> dict[str, str]:
    """Test endpoint for checking API availability through Swagger UI."""
    return {"message": "Automated Invoice API is running"}


@router.post(
    "/register",
    response_model=UserResponse,
    status_code=202,
)
def create_user(user_data: UserRegistration) -> UserResponse:
    return create_pending_user(user_data)
