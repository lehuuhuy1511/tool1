import openpyxl
import random

def generate_fake_accounts(filename="login.xlsx", count=10):
    wb = openpyxl.Workbook()
    ws = wb.active

    # Ghi tiêu đề cột
    ws.append(["Email", "Username", "Password", "Phone"])

    for i in range(1, count + 1):
        email = f"testuser{i}@example.com"
        username = f"testuser{i}"
        password = f"Pass{i:03d}!"
        phone = f"09{random.randint(10000000, 99999999)}"
        ws.append([email, username, password, phone])

    wb.save(filename)
    print(f"✅ Đã tạo file {filename} với {count} tài khoản.")

if __name__ == "__main__":
    generate_fake_accounts(count=5)  # Bạn có thể đổi thành 50, 100, v.v.
