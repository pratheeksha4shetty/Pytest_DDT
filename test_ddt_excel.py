import pytest
from pathlib import Path
from openpyxl import load_workbook


def read_test_data():

    file_path = Path(__file__).with_name("login_data.xlsx")

    workbook = load_workbook(file_path, data_only=True)
    sheet = workbook.active

    data = []

    for row in sheet.iter_rows(min_row=2, values_only=True):

        username, password, expected = row

        data.append((
            str(username or "").strip(),
            str(password or "").strip(),
            expected
        ))

    workbook.close()

    return data


@pytest.mark.parametrize(
    "username,password,expected",
    read_test_data()
)
def test_login(username, password, expected):

    actual = username == "admin" and password == "admin123"

    assert actual == expected