from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Khởi tạo trình duyệt
driver = webdriver.Chrome()

# Truy cập trang web
driver.get("https://www.pokemoncenter-online.com/login/")  # Đổi thành URL thật

# Đợi trường email xuất hiện
email_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.CSS_SELECTOR, "#login-form-regist-email"))
)

# Gửi dữ liệu qua JavaScript (giống document.querySelector().value = "...")
driver.execute_script("arguments[0].value = 'dngo62811@gmail.com'; arguments[0].dispatchEvent(new Event('input', { bubbles: true }));", email_input)
try:
    button = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#form2Button"))
    )
    driver.execute_script("""
        arguments[0].removeAttribute('disabled');
        arguments[0].style.pointerEvents = 'auto';
        arguments[0].click();
    """, button)
except Exception as e:
    print("Không tìm thấy nút #form2Button:", e)
try:
    # Đợi phần tử xuất hiện
    link = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, "#send-confirmation-email"))
    )

    # Gửi sự kiện MouseEvent click giống JavaScript
    driver.execute_script("""
        const evt = new MouseEvent('click', {
            view: window,
            bubbles: true,
            cancelable: true
        });
        arguments[0].dispatchEvent(evt);
    """, link)

except Exception as e:
    print("Không tìm thấy hoặc không thể click vào #send-confirmation-email:", e)
# Tạm dừng để kiểm tra kết quả
input("Nhấn Enter để thoát...")

# Đóng trình duyệt
driver.quit()
