import imaplib
import email
import re
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# ===================== THÔNG TIN GMAIL ======================
EMAIL_ACCOUNT = "dngo62811@gmail.com"
EMAIL_PASSWORD = "amq9gjzaqlx8iIC"

# ===================== THÔNG TIN FORM ======================
info_to_fill = {
    "nickname": "huy123",
    "last_name": "グエン",         # Katakana của "Nguyen"
    "first_name": "フィ",          # Katakana tên
    "last_kana": "グエン",        # Furigana (họ)
    "first_kana": "フィ",         # Furigana (tên)
    "birth_year": "1995",
    "birth_month": "4",
    "birth_day": "1"
}

# ===================== ĐỌC GMAIL ======================
def fetch_latest_token_link():
    print("🔍 Đang kiểm tra email...")
    mail = imaplib.IMAP4_SSL("imap.gmail.com")
    mail.login(EMAIL_ACCOUNT, EMAIL_PASSWORD)
    mail.select("inbox")

    status, messages = mail.search(None, 'ALL')
    message_ids = messages[0].split()

    for msg_id in reversed(message_ids[-10:]):  # Kiểm tra 10 email gần nhất
        _, msg_data = mail.fetch(msg_id, "(RFC822)")
        for response_part in msg_data:
            if isinstance(response_part, tuple):
                msg = email.message_from_bytes(response_part[1])
                if msg.is_multipart():
                    for part in msg.walk():
                        content_type = part.get_content_type()
                        if content_type == "text/html":
                            body = part.get_payload(decode=True).decode()
                            match = re.search(r'https:\/\/www\.pokemoncenter-online\.com\/new-customer\/\?token=[\w%=-]+', body)
                            if match:
                                token_url = match.group(0)
                                print("✅ Tìm thấy token URL:", token_url)
                                return token_url
    print("❌ Không tìm thấy token URL trong email")
    return None

# ===================== MỞ FORM VÀ ĐIỀN ======================
def fill_pokemon_form(token_url):
    print("🌐 Đang mở trình duyệt và điền form...")
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.get(token_url)
    wait = WebDriverWait(driver, 20)

    try:
        wait.until(EC.presence_of_element_located((By.ID, "login-form-regist-nickname"))).send_keys(info_to_fill["nickname"])
        driver.find_element(By.ID, "login-form-regist-familyname").send_keys(info_to_fill["last_name"])
        driver.find_element(By.ID, "login-form-regist-firstname").send_keys(info_to_fill["first_name"])
        driver.find_element(By.ID, "login-form-regist-familyname-kana").send_keys(info_to_fill["last_kana"])
        driver.find_element(By.ID, "login-form-regist-firstname-kana").send_keys(info_to_fill["first_kana"])
        Select(driver.find_element(By.ID, "login-form-regist-year")).select_by_value(info_to_fill["birth_year"])
        Select(driver.find_element(By.ID, "login-form-regist-month")).select_by_value(info_to_fill["birth_month"])
        Select(driver.find_element(By.ID, "login-form-regist-day")).select_by_value(info_to_fill["birth_day"])
        print("✅ Đã điền xong form!")
        time.sleep(15)
    except Exception as e:
        print("❌ Lỗi khi điền form:", e)
    finally:
        driver.quit()

# ===================== CHẠY ======================
if __name__ == "__main__":
    token_url = fetch_latest_token_link()
    if token_url:
        fill_pokemon_form(token_url)
