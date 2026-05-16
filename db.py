import sqlite3

DB_NAME = 'school_data.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS schedule (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            content TEXT
        )
    ''')
    
    cursor.execute(
        'INSERT OR IGNORE INTO schedule (id, content) VALUES (1, "Расписание пока не добавлено.")'
    )
    
    conn.commit()
    conn.close()

def get_schedule():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT content FROM schedule WHERE id = 1')
    result = cursor.fetchone()
    conn.close()
    
    return result[0] if result else "Расписание не найдено."

def update_schedule(new_content):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('UPDATE schedule SET content = ? WHERE id = 1', (new_content,))
    conn.commit()
    conn.close()
