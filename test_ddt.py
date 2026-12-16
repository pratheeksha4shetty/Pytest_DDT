import pytest

@pytest.mark.parametrize("username,password", [
    ("admin", "admin123"),
    ("user1", "pass123"),
    ("admin", "wrong123"),
    ("", "")
])

def test_login(username, password):

    print("Username:", username)
    print("Password:", password)

    if username == "admin" and password == "admin123":
        assert True
    else:
        assert False