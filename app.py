import os
import sqlite3
import pymysql
from flask import Flask, jsonify, render_template

app = Flask(__name__)

SQLITE_PATH = os.environ.get("SQLITE_PATH", "app.db")


def use_mysql():
    return bool(os.environ.get("DB_HOST"))


def init_sqlite():
    conn = sqlite3.connect(SQLITE_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS user (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
        """
    )
    cur.execute("SELECT COUNT(*) FROM user")
    if cur.fetchone()[0] == 0:
        cur.executemany(
            "INSERT INTO user (name) VALUES (?)",
            [
                ("Tran Truong Hoang Nhan",),
                ("Nguyen Van An",),
                ("Le Thi Binh",),
            ],
        )
    conn.commit()
    conn.close()


def get_mysql_conn():
    return pymysql.connect(
        host=os.environ.get("DB_HOST"),
        port=int(os.environ.get("DB_PORT", 3306)),
        user=os.environ.get("DB_USER", "devuser"),
        password=os.environ.get("DB_PASS", "devpass123"),
        database=os.environ.get("DB_NAME", "de03_db"),
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )


def fetch_users():
    if use_mysql():
        conn = get_mysql_conn()
        with conn:
            with conn.cursor() as cur:
                cur.execute("SELECT id, name FROM `user` ORDER BY id ASC")
                return cur.fetchall(), "MySQL 8"
    init_sqlite()
    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT id, name FROM user ORDER BY id ASC").fetchall()
    conn.close()
    return [dict(r) for r in rows], "SQLite"


@app.route("/")
def index():
    users, db_engine = fetch_users()
    return render_template("index.html", users=users, db_engine=db_engine)


@app.route("/health")
def health():
    return jsonify({"status": "ok", "db": "mysql" if use_mysql() else "sqlite"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
