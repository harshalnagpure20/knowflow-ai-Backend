from sqlalchemy import create_engine # creates database engine
from sqlalchemy.orm import 
DeclarativeBase, #Base class for defining database models
sessionmaker #Creates a factory for database sessions

from app.core.config import settings

# ---------------------------------------------------------
# 1. DATABASE ENGINE
# ---------------------------------------------------------

# The engine manages connections between our Python application
# and PostgreSQL.
#
# settings.database_url contains the database connection string.
#
# pool_pre_ping=True checks whether a database connection is still
# alive before using it. If a connection is stale, SQLAlchemy
# can replace it instead of using a broken connection.
engine = create_engine(
    settings.database_url,
    pool_size=5
    max_overflow=15,
    pool_timeout=30,
    pool_pre_ping=True,
)

# ---------------------------------------------------------
# 2. DATABASE SESSION FACTORY
# ---------------------------------------------------------

# sessionmaker is a factory that creates individual database sessions.
#
# Each API request can get its own session to perform database operations.
#
# bind=engine connects these sessions to our database engine.
# autoflush=False prevents automatic flushing before queries.
# autocommit=False means we explicitly control transaction commits.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
)


# ---------------------------------------------------------
# 3. BASE CLASS FOR DATABASE MODELS
# ---------------------------------------------------------

# All our SQLAlchemy database models will inherit from this class.
#
# For example:
# class User(Base):
#     __tablename__ = "users"
#
# This tells SQLAlchemy that User represents a database table.
class Base(DeclarativeBase):
    pass


# ---------------------------------------------------------
# 4. DATABASE DEPENDENCY FOR FASTAPI
# ---------------------------------------------------------

# FastAPI will call this function whenever an API endpoint
# requests a database session using Depends(get_db).
#
# yield provides the session to the API endpoint.
# After the request finishes, the finally block executes
# and closes the database session.
#
# This ensures that database sessions are not left open
# unnecessarily.
def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()