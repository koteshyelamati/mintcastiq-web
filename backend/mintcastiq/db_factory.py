from typing import Generator, Optional

import os
from sqlalchemy import create_engine, Engine
from sqlalchemy.orm import sessionmaker, Session

# Use environment variables for secrets (never hardcode in repo)
postgres_user: Optional[str] = os.getenv("POSTGRES_USER")
postgres_password: Optional[str] = os.getenv("POSTGRES_PASSWORD")
db_host: Optional[str] = os.getenv("DB_IP")
port: Optional[str] = os.getenv("POSTGRES_PORT")
db_name: Optional[str] = os.getenv("POSTGRES_DB")
DATABASE_URL: str = f"postgresql://{postgres_user}:{postgres_password}@{db_host}:{port}/{db_name}"

# Create engine with connection pooling
engine: Engine = create_engine(
        DATABASE_URL,
        pool_size=10,        # number of persistent connections
        max_overflow=5,      # extra connections allowed beyond pool_size
        pool_timeout=30,     # seconds to wait before failing
        pool_recycle=1800,   # recycle connections every 30 minutes
        echo=False           # set True for SQL debug logging
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
        """Provide a transactional database session for dependency injection.

            Yields a SQLAlchemy Session and ensures it is closed after use,
                even if an exception is raised during request handling.

                    Yields:
                            Session: An active SQLAlchemy database session.
                                """
        db: Session = SessionLocal()
        try:
                    yield db
finally:
        db.close()
