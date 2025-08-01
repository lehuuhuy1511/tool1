from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

info_to_fill = {
    "nickname": "huy123",
    "last_name": "グエン",
    "first_name": "フィ",
    "last_kana": "グエン",
    "first_kana": "フィ",
    "birth_year": "1995",
    "birth_month": "4",
    "birth_day": "1"
}

def open_and_fill_pokemon_register():
    driver = webdriver.Chrome()
    try:
        driver.get("https://www.pokemoncenter-online.com/new-customer/?token=THAY_TOKEN_VAO_DAY")

        wait = WebDriverWait(driver, 20)

        # Biệt danh
        nickname_input = wait.until(EC.presence_of_element_located((By.ID, "login-form-regist-nickname")))
        nickname_input.send_keys(info_to_fill["nickname"])

        # Họ tên
        wait.until(EC.presence_of_element_located((By.ID, "login-form-regist-familyname"))).send_keys(info_to_fill["last_name"])
        driver.find_element(By.ID, "login-form-regist-firstname").send_keys(info_to_fill["first_name"])

        # フリガナ
        driver.find_element(By.ID, "login-form-regist-familyname-kana").send_keys(info_to_fill["last_kana"])
        driver.find_element(By.ID, "login-form-regist-firstname-kana").send_keys(info_to_fill["first_kana"])

        # Ngày sinh
        Select(driver.find_element(By.ID, "login-form-regist-year")).select_by_value(info_to_fill["birth_year"])
        Select(driver.find_element(By.ID, "login-form-regist-month")).select_by_value(info_to_fill["birth_month"])
        Select(driver.find_element(By.ID, "login-form-regist-day")).select_by_value(info_to_fill["birth_day"])

        print("✅ Đã điền thông tin xong.")
        time.sleep(20)  # Cho bạn kiểm tra trước khi đóng

    except Exception as e:
        print("❌ Lỗi khi điền thông tin:", e)
        time.sleep(20)  # Giữ trình duyệt mở để bạn xem lỗi
    finally:
        driver.quit()

if __name__ == "__main__":
    open_and_fill_pokemon_register()
