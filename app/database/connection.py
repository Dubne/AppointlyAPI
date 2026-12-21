from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

engine = create_async_engine(
    url="postgresql+asyncpg://appointly_user:1234@localhost:5432/appointly_db",
)

async_session_fabric = async_sessionmaker(engine, expire_on_commit=False)

async def get_db():
    async with async_session_fabric() as session:
        yield session