import pytest
import csv
from pathlib import Path

def read_test_data():
    file_path = Path(__file__).with_name("login_data.csv")

    with open(file_path, "r", newline="") as file:
        reader = csv.DictReader(file)

        return [
            (
                row["username"].strip(),
                row["password"].strip(),
                row["expected"].strip() == "True"
            )
            for row in reader
        ]


@pytest.mark.parametrize(
    "username,password,expected",
    read_test_data()
)
def test_login(username, password, expected):

    actual = username == "admin" and password == "admin123"

    assert actual == expected