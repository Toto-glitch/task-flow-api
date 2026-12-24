from sqlalchemy import Index, String, func
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class User(Base):
    __tablename__ = "users"

    username: Mapped[str] = mapped_column(String(120), unique=True)
    email: Mapped[str] = mapped_column(String(320), unique=True)
    hashed_password: Mapped[str] = mapped_column(String(255))

    __table_args__ = (
        Index("ui_username_lower", func.lower(username), unique=True),
        Index("ui_email_lower", func.lower(email), unique=True),
    )
