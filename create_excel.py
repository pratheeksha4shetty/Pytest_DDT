from openpyxl import Workbook

workbook = Workbook()
sheet = workbook.active
sheet.title = "Sheet1"

data = [
    ["username", "password", "expected"],
    ["admin", "admin123", True],
    ["user1", "pass123", False],
    ["admin", "wrong123", False],
    ["", "", False]
]

for row in data:
    sheet.append(row)

workbook.save("login_data.xlsx")

print("Excel file created successfully!")