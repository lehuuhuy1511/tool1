from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import time

# ⚙️ Cấu hình Chrome
options = Options()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(options=options)

try:
    # 🔗 Truy cập trang login
    driver.get("https://www.pokemoncenter-online.com/login/")
    time.sleep(5)  # chờ load

    # 📧 Email cần nhập
    email = "example@gmail.com"

    # 🧠 Gán giá trị bằng JavaScript vì Selenium không thao tác được trực tiếp
    js_code = f'document.getElementById("login__email").value = "{email}";'
    driver.execute_script(js_code)

    # 🔎 Kiểm tra lại kết quả
    value = driver.execute_script('return document.getElementById("login__email").value;')
    print("✅ Đã nhập email:", value)

    time.sleep(10)  # để xem kết quả
finally:
    driver.quit()
