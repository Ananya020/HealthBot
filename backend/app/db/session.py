from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker
from app.core.config import settings
from app.db.base import Base  # <-- import Base

# Create async engine
engine = create_async_engine(settings.DATABASE_URL, future=True, echo=True)

# Session factory
async_session_maker = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)

# Dependency for FastAPI
async def get_db() -> AsyncSession:
    async with async_session_maker() as session:
        yield session
