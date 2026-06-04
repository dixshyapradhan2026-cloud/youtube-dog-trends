import sqlite3

conn = sqlite3.connect('dog_youtube.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS videos (
        video_id TEXT PRIMARY KEY,
        title TEXT,
        channel TEXT,
        published_date TEXT,
        views INTEGER,
        fetched_date TEXT
    )
''')

conn.commit()
conn.close()
print("Database created!")