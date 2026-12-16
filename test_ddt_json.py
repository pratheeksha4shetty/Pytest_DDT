import pytest
import json
from pathlib import Path


def read_test_data():

    file_path = Path(__file__).with_name("login_data.json")

    with open(file_path, "r") as file:
        data = json.load(file)

    return [
        (
            row["username"],
            row["password"],
            row["expected"]
        )
        for row in data
    ]


@pytest.mark.parametrize(
    "username,password,expected",
    read_test_data()
)
def test_login(username, password, expected):

    actual = username == "admin" and password == "admin123"

    assert actual == expected