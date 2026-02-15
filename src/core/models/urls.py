from datetime import datetime

from sqlalchemy import DateTime, Integer, String, func
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class Url(Base):
	__tablename__ = "urls"

	id: Mapped[int] = mapped_column(
		Integer,
		primary_key=True,
		autoincrement=True,
	)

	key: Mapped[str] = mapped_column(
		String,
		unique=True,
		nullable=False,
	)

	url: Mapped[str] = mapped_column(
		String,
		unique=True,
		nullable=False,
	)

	created_at: Mapped[datetime] = mapped_column(
		DateTime,
		default=func.now(),
	)
