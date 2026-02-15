from dataclasses import dataclass
from datetime import datetime


@dataclass
class UrlDTO:
	id: int | None = None
	key: str | None = None
	url: str | None = None
	created_at: datetime | None = None