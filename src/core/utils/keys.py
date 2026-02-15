import secrets


async def generate_key() -> str:
	return secrets.token_urlsafe(4)
