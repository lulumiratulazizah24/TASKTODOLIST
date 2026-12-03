
import sqlite3
import os
from contextlib import contextmanager
from models import Task


class TaskRepository:
    """Class untuk mengelola penyimpanan tugas."""

    def __init__(self, db_path=None):
        self.__db_path = db_path or os.getenv(
            "DB_PATH", "daily_task.db"
        )

        os.makedirs(
            os.path.dirname(os.path.abspath(self.__db_path)),
            exist_ok=True
        )

    @contextmanager
    def get_connection(self):
        connection = sqlite3.connect(self.__db_path)
        connection.row_factory = sqlite3.Row

        try:
            yield connection
            connection.commit()
        except sqlite3.Error:
            connection.rollback()
            raise
        finally:
            connection.close()

    def initialize_database(self):
        with self.get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    description TEXT DEFAULT '',
                    is_completed INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def get_all_tasks(self):
        with self.get_connection() as conn:
            rows = conn.execute(
                "SELECT * FROM tasks ORDER BY id DESC"
            ).fetchall()

            return [
                Task(
                    title=row["title"],
                    description=row["description"],
                    task_id=row["id"],
                    is_completed=row["is_completed"],
                    created_at=row["created_at"]
                )
                for row in rows
            ]

    def get_task_by_id(self, task_id):
        with self.get_connection() as conn:
            row = conn.execute(
                "SELECT * FROM tasks WHERE id = ?",
                (task_id,)
            ).fetchone()

            if row is None:
                return None

            return Task(
                title=row["title"],
                description=row["description"],
                task_id=row["id"],
                is_completed=row["is_completed"],
                created_at=row["created_at"]
            )

    def add_task(self, title, description):
        with self.get_connection() as conn:
            cursor = conn.execute(
                """
                INSERT INTO tasks (title, description)
                VALUES (?, ?)
                """,
                (title, description)
            )

            return cursor.lastrowid

    def update_task(self, task_id, title, description):
        with self.get_connection() as conn:
            cursor = conn.execute(
                """
                UPDATE tasks
                SET title = ?, description = ?
                WHERE id = ?
                """,
                (title, description, task_id)
            )

            return cursor.rowcount > 0

    def complete_task(self, task_id, status):
        with self.get_connection() as conn:
            cursor = conn.execute(
                """
                UPDATE tasks
                SET is_completed = ?
                WHERE id = ?
                """,
                (int(status), task_id)
            )

            return cursor.rowcount > 0

    def delete_task(self, task_id):
        with self.get_connection() as conn:
            cursor = conn.execute(
                "DELETE FROM tasks WHERE id = ?",
                (task_id,)
            )

            return cursor.rowcount > 0
