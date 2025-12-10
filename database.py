import aiosqlite
from config import ADMIN_ID

DB_FILE = "managers.db"

async def init_db():
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS managers (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                full_name TEXT,
                added_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                added_by INTEGER
            );
        """)
        await db.commit()

async def add_manager(user_id: int, username: str, full_name: str, added_by: int):
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute("""
            INSERT OR REPLACE INTO managers (user_id, username, full_name, added_by)
            VALUES (?, ?, ?, ?)
        """, (user_id, username, full_name, added_by))
        await db.commit()

async def remove_manager(user_id: int):
    async with aiosqlite.connect(DB_FILE) as db:
        await db.execute("DELETE FROM managers WHERE user_id = ?", (user_id,))
        await db.commit()

async def list_managers():
    async with aiosqlite.connect(DB_FILE) as db:
        async with db.execute("SELECT user_id, username, full_name FROM managers") as cursor:
            return await cursor.fetchall()

async def is_manager(user_id: int) -> bool:
    if user_id == ADMIN_ID:
        return True
    async with aiosqlite.connect(DB_FILE) as db:
        async with db.execute("SELECT 1 FROM managers WHERE user_id = ?", (user_id,)) as cursor:
            return await cursor.fetchone() is not None

async def is_admin(user_id: int) -> bool:
    return user_id == ADMIN_ID