import sqlite3

connection = sqlite3.connect("login_data.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS login_data (
    username TEXT,
    password TEXT,
    expected INTEGER
)
""")

cursor.execute("DELETE FROM login_data")

data = [
    ("admin", "admin123", 1),
    ("user1", "pass123", 0),
    ("admin", "wrong123", 0),
    ("", "", 0)
]

cursor.executemany(
    "INSERT INTO login_data VALUES (?, ?, ?)",
    data
)

connection.commit()
connection.close()

print("Database created and test data inserted successfully!")