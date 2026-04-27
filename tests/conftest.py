import pytest
from httpx import AsyncClient, ASGITransport
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from app.main import app
from app.db.base import Base as AppBase
from app.config import settings

TEST_DB_URL = "sqlite+aiosqlite:///:memory:"


@pytest.fixture(scope="function")
async def test_engine():
    engine = create_async_engine(TEST_DB_URL, echo=False)
    async with engine.begin() as conn:
        await conn.run_sync(AppBase.metadata.create_all)
    yield engine
    async with engine.begin() as conn:
        await conn.run_sync(AppBase.metadata.drop_all)
    await engine.dispose()


@pytest.fixture
async def db(test_engine):
    TestSession = async_sessionmaker(test_engine, class_=AsyncSession, expire_on_commit=False)
    async with TestSession() as session:
        yield session
        await session.rollback()


@pytest.fixture
async def client(db):
    from app.db.base import get_db

    app.dependency_overrides[get_db] = lambda: db
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
async def user(db):
    from app.auth.models import User
    from app.core.security import hash_password

    user = User(email="test@example.com", hashed_password=hash_password("password123"), is_active=True)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


@pytest.fixture
async def token(client, user):
    from app.core.security import create_access_token

    return create_access_token(data={"sub": str(user.id)})
