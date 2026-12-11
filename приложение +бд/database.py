from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent / "tasks.db"


class TaskDatabase:

  def __init__(self, db_path=DB_PATH):
    self.conn = sqlite3.connect(db_path)
    self.cursor = self.conn.cursor()
    self.create_table()

  def create_table(self):
    self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL
            )
        """)
    self.conn.commit()

  def get_tasks(self):
    self.cursor.execute("SELECT id, title FROM tasks ORDER BY id ASC")
    return self.cursor.fetchall()

  def add_task(self, title):
    self.cursor.execute("INSERT INTO tasks (title) VALUES (?)", (title,))
    self.conn.commit()
    return self.cursor.lastrowid

  def delete_task(self, task_id):
    self.cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    self.conn.commit()

  def clear_tasks(self):
    self.cursor.execute("DELETE FROM tasks")
    self.conn.commit()

  def close(self):
    self.conn.close()