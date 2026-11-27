#Подключение к БД и создание таблицы
from getpass import getpass
import os
from pathlib import Path
from dotenv import load_dotenv
import psycopg

load_dotenv(Path(__file__).resolve().parents[1]/".env")

def get_data():
    with psycopg.connect(
        host=os.environ["DB_HOST"],
        port=os.environ["DB_PORT"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
    ) as conn:
        getData = conn.execute("SELECT id, name, documentnum FROM set_of_documens")
        return create_book(getData.fetchall())

#Добавление данных
def push_data():
    with psycopg.connect(
    host=os.environ["DB_HOST"],
    port=os.environ["DB_PORT"],
    dbname=os.environ["DB_NAME"],
    user=os.environ["DB_USER"],
    password=os.environ["DB_PASSWORD"],
) as conn:
        adding_data = conn.execute(
        "INSERT INTO set_of_documens (name, documentnum) VALUES(%s, %s)",
        ("", 3),
    )

def create_book(rows):
    for row in rows:
        column = ("id", "name", "documentnum")
        book = dict(zip(column, row))
        return book