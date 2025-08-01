from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# Danh sách email
a = [
    "dngo62811@gmail.com",
    "tranduclan127@gmail.com",
    "tkimson711@gmail.com"
]

for email_value in a:
    print(f"\n🔁 Đang xử lý email: {email_value}")

    # Cấu hình để giữ trình duyệt mở
    options = Options()
    options.add_experimental_option("detach", True)

    # Mở trình duyệt
    driver = webdriver.Chrome(options=options)

    # Mở trang
    driver.get("https://www.pokemoncenter-online.com/login")

    # Chờ trang tải xong
    time.sleep(3)

    # Nhập email
    try:
        email_input = driver.find_element(By.ID, "login-form-regist-email")
        email_input.clear()
        email_input.send_keys(email_value)
        print(f"✅ Đã nhập email: {email_value}")
    except Exception as e:
        print("❌ Không tìm thấy ô nhập email:", e)
        driver.save_screenshot(f"error_email_{email_value}.png")

    # Bỏ disable và click nút "form2Button"
    try:
        button = driver.find_element(By.ID, "form2Button")
        driver.execute_script("arguments[0].removeAttribute('disabled');", button)
        driver.execute_script("arguments[0].style.pointerEvents = 'auto';", button)
        button.click()
        print("✅ Đã click nút form2Button")
    except Exception as e:
        print("❌ Không thể click nút form2Button:", e)

 # Đợi thêm 5 giây để quan sát
    time.sleep(1)

    # Click vào link xác nhận
    try:
        time.sleep(2)
        link = driver.find_element(By.ID, "send-confirmation-email")
        driver.execute_script("arguments[0].click();", link)
        print("✅ Đã click link send-confirmation-email")
    except Exception as e:
        print("❌ Không thể click link send-confirmation-email:", e)

    # Đợi thêm 5 giây để quan sát
    time.sleep(5)

    # Đóng trình duyệt
    driver.quit()

# Kết thúc
input("🎉 Hoàn tất. Nhấn Enter để thoát...")
