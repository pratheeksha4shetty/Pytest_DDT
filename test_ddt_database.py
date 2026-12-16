import pytest
import sqlite3
from pathlib import Path


def read_test_data():

    db_path = Path(__file__).with_name("login_data.db")

    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute(
        "SELECT username, password, expected FROM login_data"
    )

    rows = cursor.fetchall()
    connection.close()

    return [
        (username or "", password or "", bool(expected))
        for username, password, expected in rows
    ]


@pytest.mark.parametrize(
    "username,password,expected",
    read_test_data()
)
def test_login(username, password, expected):

    actual = username == "admin" and password == "admin123"

    assert actual == expected