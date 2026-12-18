import os
import sqlite3
from flask import Flask

app = Flask(__name__)

def get_users():
    if os.getenv("DB_HOST"):
        import mysql.connector
        conn = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER", "teamuser"),
            password=os.getenv("DB_PASSWORD", "teampass"),
            database=os.getenv("DB_NAME", "userdb"),
        )
        cur = conn.cursor()
        cur.execute("SELECT id, name FROM user ORDER BY id")
        rows = cur.fetchall()
        cur.close()
        conn.close()
        return rows, "MySQL 8"
    else:
        conn = sqlite3.connect("users.db")
        cur = conn.cursor()
        cur.execute("CREATE TABLE IF NOT EXISTS user (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL)")
        cur.execute("SELECT COUNT(*) FROM user")
        if cur.fetchone()[0] == 0:
            cur.executemany("INSERT INTO user (name) VALUES (?)", [("Huynh Minh Tam",), ("Nguyen Van A",), ("Tran Thi B",)])
            conn.commit()
        cur.execute("SELECT id, name FROM user ORDER BY id")
        rows = cur.fetchall()
        conn.close()
        return rows, "SQLite"

@app.route("/")
def home():
    rows, db_type = get_users()
    tr = "".join(f"<tr><td>{r[0]}</td><td>{r[1]}</td></tr>" for r in rows)
    return f"<h1>Xin chao</h1><h1>Xin chao</h1><h1>Xin chao</h1><h2>Danh sach User ({db_type}) - De 03</h2><table border='1' cellpadding='8'><tr><th>ID</th><th>Name</th></tr>{tr}</table>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

@app.route("/health")
def health():
    return {"status": "ok", "feature": "add-users"}
