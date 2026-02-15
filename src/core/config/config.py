from pathlib import Path

from pydantic import BaseModel
from pydantic_settings import (
	BaseSettings,
	EnvSettingsSource,
	JsonConfigSettingsSource,
	PydanticBaseSettingsSource,
	SettingsConfigDict,
	TomlConfigSettingsSource,
)

if __name__ == "__main__":
	import sys

	BASE_DIR = Path(__file__).parent.parent.parent.parent
	sys.path.append(str(BASE_DIR))


BASE_DIR = Path(__file__).parent.parent.parent.parent
ENV_PATH = BASE_DIR.joinpath(".env")
JSON_SETTINGS_PATH = BASE_DIR.joinpath("config.json")
TOML_SETTINGS_PATH = BASE_DIR.joinpath("config.toml")

PathsSourcesDict: dict[Path, type[PydanticBaseSettingsSource]] = {
	TOML_SETTINGS_PATH: TomlConfigSettingsSource,
	JSON_SETTINGS_PATH: JsonConfigSettingsSource,
	ENV_PATH: EnvSettingsSource,
}


class App(BaseModel):
	host: str = "0.0.0.0"
	port: int = 8000
	title: str = "UrlShortener"
	version: str = "0.0.1"
	reload: bool = False
	docs_path: str = "/docs"


class Database(BaseModel):
	host: str = "localhost"
	port: int = 5432
	username: str = "postgres"
	password: str = "postgres"
	database: str = "postgres"
	echo: bool = False

	@property
	def database_url(self) -> str:
		"""

		:return: async postgres url
		"""
		return f"postgresql+psycopg://{self.username}:{self.password}@{self.host}:{self.port}/{self.database}"


class Config(BaseSettings):
	model_config = SettingsConfigDict(
		extra="ignore",
		env_file=ENV_PATH,
		json_file=JSON_SETTINGS_PATH,
		toml_file=TOML_SETTINGS_PATH,
		env_file_encoding="utf-8",
		env_nested_delimiter="__",
		case_sensitive=False,
	)

	app: App = App()
	database: Database = Database()

	@classmethod
	def settings_customise_sources(
		cls,
		settings_cls: type[BaseSettings],
		init_settings: PydanticBaseSettingsSource,  # noqa: ARG003
		env_settings: PydanticBaseSettingsSource,  # noqa: ARG003
		dotenv_settings: PydanticBaseSettingsSource,  # noqa: ARG003
		file_secret_settings: PydanticBaseSettingsSource,  # noqa: ARG003
	) -> tuple[PydanticBaseSettingsSource, ...]:
		res = [
			method(settings_cls)
			for path, method in PathsSourcesDict.items()
			if path.exists()
		]
		return EnvSettingsSource(settings_cls), *res


cfg = Config()

if __name__ == "__main__":
	print(cfg.database.database_url)
