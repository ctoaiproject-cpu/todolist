import sqlite3
import pandas as pd
from datetime import datetime

DB_NAME = "tasks.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT,
            priority TEXT,
            status TEXT,
            due_date TEXT,
            notes TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_tasks():
    conn = sqlite3.connect(DB_NAME)
    df = pd.read_sql_query("SELECT * FROM tasks", conn)
    conn.close()
    return df

def add_task(title, category, priority, status, due_date, notes):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        INSERT INTO tasks (title, category, priority, status, due_date, notes)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (title, category, priority, status, due_date, notes))
    conn.commit()
    conn.close()

def update_task_row(task_id, updates):
    if not updates:
        return
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    
    query = "UPDATE tasks SET "
    params = []
    for key, value in updates.items():
        query += f"{key} = ?, "
        params.append(value)
    
    query = query.rstrip(", ") + " WHERE id = ?"
    params.append(task_id)
    
    c.execute(query, params)
    conn.commit()
    conn.close()

def bulk_update_tasks(df):
    conn = sqlite3.connect(DB_NAME)
    # Ensure ID column is handled: if it's dynamic, some IDs might be None
    # For a simple app, we'll just overwrite. 
    # To preserve the schema (PK, etc.), we delete and append.
    c = conn.cursor()
    c.execute("DELETE FROM tasks")
    conn.commit()
    
    # Drop the ID column if we want SQLite to regenerate it for new rows, 
    # but we want to keep IDs for existing rows.
    # Actually, if we use 'append', and the DF has an 'id' column, 
    # SQLite will use those IDs. If 'id' is None/NaN, it might cause issues or be handled.
    
    # Let's make sure 'id' is valid
    df = df.copy()
    # If ID is NaN (new rows), let SQLite handle it by not providing it
    if 'id' in df.columns:
        # Rows with ID 0 or NaN are considered new
        new_rows = df[df['id'].isna() | (df['id'] == 0)].copy()
        existing_rows = df[df['id'].notna() & (df['id'] != 0)].copy()
        
        # Append existing rows with their IDs
        existing_rows.to_sql('tasks', conn, if_exists='append', index=False)
        
        # Append new rows without ID column to let SQLite auto-increment
        if not new_rows.empty:
            new_rows = new_rows.drop(columns=['id'])
            new_rows.to_sql('tasks', conn, if_exists='append', index=False)
    else:
        df.to_sql('tasks', conn, if_exists='append', index=False)
        
    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()
