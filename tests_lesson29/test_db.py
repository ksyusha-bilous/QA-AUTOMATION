import time
import pytest
import psycopg2
from psycopg2 import OperationalError

# Конфігурація підключення до Postgres
DB_CONFIG = {
    "host": "db",  # назва сервісу з docker-compose
    "port": 5432,
    "user": "test_user",
    "password": "test_password",
    "database": "test_db"
}

# Фікстура для підключення з повторними спробами
@pytest.fixture(scope="module")
def db_connection():
    retries = 5
    delay = 3  # секунд між спробами
    for i in range(retries):
        try:
            conn = psycopg2.connect(**DB_CONFIG)
            yield conn
            conn.close()
            return
        except OperationalError:
            print(f"DB not ready, retry {i+1}/{retries}...")
            time.sleep(delay)
    raise Exception("Cannot connect to DB after retries")

def test_insert(db_connection):
    cur = db_connection.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS test_table (id SERIAL PRIMARY KEY, name TEXT);")
    cur.execute("INSERT INTO test_table (name) VALUES ('Alice');")
    db_connection.commit()
    cur.execute("SELECT name FROM test_table WHERE name='Alice';")
    result = cur.fetchone()
    assert result[0] == 'Alice'

def test_update(db_connection):
    cur = db_connection.cursor()
    cur.execute("UPDATE test_table SET name='Bob' WHERE name='Alice';")
    db_connection.commit()
    cur.execute("SELECT name FROM test_table WHERE name='Bob';")
    result = cur.fetchone()
    assert result[0] == 'Bob'

def test_select(db_connection):
    cur = db_connection.cursor()
    cur.execute("SELECT * FROM test_table;")
    rows = cur.fetchall()
    assert len(rows) > 0

def test_delete(db_connection):
    cur = db_connection.cursor()
    cur.execute("DELETE FROM test_table WHERE name='Bob';")
    db_connection.commit()
    cur.execute("SELECT * FROM test_table WHERE name='Bob';")
    result = cur.fetchone()
    assert result is None