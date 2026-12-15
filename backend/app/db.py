from sqlalchemy import URL, create_engine

from app.core.config import settings

url = URL.create(
    "postgresql+psycopg",
    username=settings.postgres_user,
    password=settings.postgres_password.get_secret_value(),
    host="db",
    database=settings.postgres_db,
)

engine = create_engine(url)
