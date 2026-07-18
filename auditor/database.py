import sqlite3

def connect_db():
    return sqlite3.connect("files.db")

def create_tables():
    conn =connect_db()
    cursor= conn.cursor()
    cursor.execute("" 
    "CREATE TABLE IF NOT EXISTS files (" 
    "id INTEGER PRIMARY KEY AUTOINCREMENT," 
    "file_name TEXT," 
    "file_path TEXT UNIQUE," 
    "age_days INTEGER," 
    "type TEXT," 
    "size_bytes INTEGER," 
    "moved BOOLEAN DEFAULT 0," \
    "last_modified TIMESTAMP DEFAULT CURRENT_TIMESTAMP"
    ")")
    cursor.execute("" \
    "CREATE TABLE IF NOT EXISTS runs("
    "id INTEGER PRIMARY KEY AUTOINCREMENT,"
    "timestamp TEXT,"
    "total_files_scanned INTEGER,"
    "total_size_bytes INTEGER,"
    "by_extension TEXT"
    ")")
    conn.commit()
    conn.close()


def insert_file(file_name, file_path, age_days, file_type, size_bytes):
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(
            "INSERT OR IGNORE INTO files (file_name, file_path, age_days, type, size_bytes) VALUES (?, ?, ?, ?, ?)",
            (file_name, file_path, age_days, file_type, size_bytes)
        )
    conn.commit()
    conn.close()


def insert_run(timestamp, total_files_scanned, total_size_bytes, by_extension_json):
    conn=connect_db()
    cursor=conn.cursor()
    cursor.execute("" \
    "INSERT OR IGNORE INTO runs (timestamp, total_files_scanned, total_size_bytes, by_extension) VALUES (?,?,?,?)",
    (timestamp, total_files_scanned, total_size_bytes, by_extension_json))
    conn.commit()
    conn.close()
