from config.settings import settings

from sqlalchemy import URL, create_engine
from sqlalchemy.orm import sessionmaker


class DbConfig:
    _db_url = URL.create(
        drivername="mysql+pymysql",
        username=settings.DB_USER_NAME,
        password=settings.DB_PASSWORD,
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        database=settings.DB_NAME,
    )
    _engine = create_engine(_db_url, pool_pre_ping=True)
    _session_factory = sessionmaker(bind=_engine)

    @staticmethod
    def get_db():
        db = DbConfig._session_factory()
        try:
            yield db
        finally:
            db.close()



