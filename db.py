import sqlite3
from typing import List, Dict, Any

DB_NAME = "tasks.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            task TEXT NOT NULL,
            completed BOOLEAN NOT NULL DEFAULT 0,
            category TEXT,
            priority TEXT,
            due_date TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')
    conn.commit()
    conn.close()

def add_task(user_id: int, task: str, category: str = None, priority: str = None, due_date: str = None):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO tasks (user_id, task, completed, category, priority, due_date) VALUES (?, ?, 0, ?, ?, ?)",
              (user_id, task, category, priority, due_date))
    conn.commit()
    conn.close()

def get_tasks(user_id: int) -> List[Dict[str, Any]]:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id, task, completed, category, priority, due_date FROM tasks WHERE user_id = ?", (user_id,))
    rows = c.fetchall()
    conn.close()
    return [
        {"id": row[0], "task": row[1], "completed": bool(row[2]), "category": row[3], "priority": row[4], "due_date": row[5]}
        for row in rows
    ]

def update_task(task_id: int, completed: bool):
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE tasks SET completed = ? WHERE id = ?", (int(completed), task_id))
    conn.commit()
    conn.close()

def delete_task(task_id: int):
    conn = get_connection()
    c = conn.cursor()
    c.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def add_user(username: str, password: str) -> int:
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
    conn.commit()
    user_id = c.lastrowid
    conn.close()
    return user_id

def get_user(username: str, password: str) -> int:
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT id FROM users WHERE username = ? AND password = ?", (username, password))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None
