import sqlite3
from pathlib import Path

DB_PATH = Path('todo.bd')

def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    with get_conn() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL UNIQUE,
            done INTEGER NOT NULL DEFAULT 0,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            priority INTAGER NOT NULL DEFAULT 1
        );
        """)

def create_task(title, priority=1):
    with get_conn() as conn:
        exists = conn.execute("SELECT 1 FROM tasks WHERE title = ?", (title,)).fetchone()
        if exists:
            return {"error": f"Задача '{title}' уже существует"}

        cur = conn.execute("INSERT INTO tasks (title, priority) VALUES (?, ?)", (title, priority))
        row = conn.execute("SELECT * FROM tasks WHERE id=?", (cur.lastrowid,)).fetchone()
        return dict(row) if row else None

def list_tasks():
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM tasks ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]

def get_task(task_id):
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
        return dict(row) if row else None

def update_task(task_id, done):
    with get_conn() as conn:
        conn.execute("UPDATE tasks SET done=? WHERE id=?", (int(done), task_id))
        row = conn.execute("SELECT * FROM tasks WHERE id=?", (task_id,)).fetchone()
        return dict(row) if row else None

def add_update_at_column():
    with get_conn() as conn:
        conn.execute('UPDATE tasks SET created_at = CURRENT_TIMESTAMP;')
        
        conn.execute("""
        CREATE TRIGGER IF NOT EXISTS trg_tasks_updated
        AFTER UPDATE ON tasks
        BEGIN
            UPDATE tasks
            SET created_at = CURRENT_TIMESTAMP
            WHERE id = NEW.id;
        END;
        """)

def delete_task(task_id):
    with get_conn() as conn:
        conn.execute("DELETE FROM tasks WHERE id=?", (task_id,))

