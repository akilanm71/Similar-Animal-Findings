from pydantic import BaseModel


import os

from dotenv import load_dotenv


load_dotenv()


class Settings(BaseModel):

    # Application
    app_name: str = "AnimalFindingsBot"
    version: str = "1.0.0"

    # API
    inaturalist_base_url: str = os.getenv(
        "INATURALIST_BASE_URL",
        "https://api.inaturalist.org/v1")

    # Database
    database_host: str = os.getenv("DATABASE_HOST", "localhost")
    database_port: int = int(os.getenv("DATABASE_PORT", 5432))
    database_name: str = os.getenv("DATABASE_NAME", "animal_findings")
    database_user: str = os.getenv("DATABASE_USER", "postgres")
    database_password: str = os.getenv("DATABASE_PASSWORD")

    # Data Collection
    observations_per_page: int = 200
    max_pages: int = 20

    # Dataset
    train_split: float = 0.8
    validation_split: float = 0.1
    test_split: float = 0.1

    # Training
    batch_size: int = 32
    epochs: int = 10
    learning_rate: float = 0.001


settings = Settings()