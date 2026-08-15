from sqlalchemy import select
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from os import getenv
from model import Model

class Database:
    def __init__(self):
        self.__engine = create_async_engine(getenv("DATABASE_URL"))
        self.__session_factory = async_sessionmaker(self.__engine)

    async def init_tables(self):
        async with self.__engine.begin() as conn:
            await conn.run_sync(Model.metadata.create_all)

    async def read_latest(self, table_name):
        table = Model.metadata.tables[table_name]
        async with self.__session_factory() as session:
            result = await session.execute(
                select(table).order_by(table.c.time.desc()).limit(1)
            )
            return result.mappings().first()

    async def write_record(self, table_name, record):
        table = Model.metadata.tables[table_name]
        async with self.__session_factory() as session:
            session.add(record)
