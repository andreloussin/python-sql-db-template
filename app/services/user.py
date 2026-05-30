from app.models.user import User
from app.repositories.user import UserRepository
from app.schemas.user import UserCreate, UserRead, UserUpdate


class UserService:
    def __init__(self, repository: UserRepository):
        self.repository = repository

    def create_user(self, payload: UserCreate) -> UserRead:
        hashed_password = self.hash_password(payload.password)

        user = User(
            email=payload.email,
            full_name=payload.full_name,
            hashed_password=hashed_password,
            role_id=payload.role_id,
        )

        created = self.repository.create(user)
        return UserRead.model_validate(created)

    def get_user(self, user_id: int) -> UserRead | None:
        user = self.repository.find(user_id)
        return None if user is None else UserRead.model_validate(user)

    def get_by_email(self, email: str) -> UserRead | None:
        user = self.repository.first(email=email)
        return None if user is None else UserRead.model_validate(user)

    def update_user(self, user_id: int, payload: UserUpdate) -> UserRead | None:
        user = self.repository.find(user_id)
        if user is None:
            return None

        data = payload.model_dump(exclude_unset=True)

        if "password" in data:
            data["hashed_password"] = self.hash_password(data.pop("password"))

        for key, value in data.items():
            setattr(user, key, value)

        updated = self.repository.update(user)
        return UserRead.model_validate(updated)

    def delete_user(self, user_id: int) -> None:
        user = self.repository.find(user_id)
        if user is not None:
            self.repository.delete(user)

    def hash_password(self, password: str) -> str:
        return password