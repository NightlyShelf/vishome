import asyncio

from database import Database
from dotenv import load_dotenv

async def main():
    load_dotenv()
    db = Database()
    await db.init_tables()

if __name__ == "__main__":
    asyncio.run(main())