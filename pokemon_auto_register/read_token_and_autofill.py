import imaplib
import email
from email.header import decode_header
import re
import time
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC

# ---- 1. Cấu hình Gmail ----
EMAIL = "your.email@gmail.com"
PASSWORD = "your-app-password"  # mật khẩu ứng dụng (không phải mật khẩu Gmail thường)
IMAP_SERVER = "imap.gmail.com"

# ---- 2. Hàm đọc link chứa token ----
def get_latest_pokemon_link():
    mail = imaplib.IMAP4_SSL(IMAP_SERVER)
    mail.login(EMAIL, PASSWORD)
    mail.select("inbox")

    status, messages = mail.search(None, '(FROM "pokemoncenter-online.com")')
    mail_ids = messages[0].split()
    latest_id = mail_ids[-1]

    status, msg_data = mail.fetch(latest_id, "(RFC822)")
    msg = email.message_from_bytes(msg_data[0][1])

    body = ""
    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            if "html" in content_type:
                body = part.get_payload(decode=True).decode()
                break
    else:
        body = msg.get_payload(decode=True).decode()

    soup = BeautifulSoup(body, "html.parser")
    link = soup.find("a", href=re.compile(r"https://www\.pokemoncenter-online\.com/new-customer/\?token="))
    if link:
        return link['href']
    return None

# ---- 3. Hàm mở trình duyệt và điền form ----
def auto_fill_pokemon_form(url):
    driver = webdriver.Chrome()
    try:
        driver.get(url)
        wait = WebDriverWait(driver, 15)

        wait.until(EC.presence_of_element_located((By.ID, "login-form-regist-nickname"))).send_keys("huy123")
        driver.find_element(By.ID, "login-form-regist-familyname").send_keys("グエン")
        driver.find_element(By.ID, "login-form-regist-firstname").send_keys("フィ")
        driver.find_element(By.ID, "login-form-regist-familyname-kana").send_keys("グエン")
        driver.find_element(By.ID, "login-form-regist-firstname-kana").send_keys("フィ")

        Select(driver.find_element(By.ID, "login-form-regist-year")).select_by_value("1995")
        Select(driver.find_element(By.ID, "login-form-regist-month")).select_by_value("4")
        Select(driver.find_element(By.ID, "login-form-regist-day")).select_by_value("1")

        print("✅ Đã điền xong form.")
        time.sleep(20)
    except Exception as e:
        print("❌ Lỗi:", e)
        time.sleep(10)
    finally:
        driver.quit()

# ---- 4. Chạy chính ----
if __name__ == "__main__":
    print("📨 Đang tìm email mới nhất...")
    link = get_latest_pokemon_link()
    if link:
        print("🔗 Link đăng ký:", link)
        auto_fill_pokemon_form(link)
    else:
        print("❌ Không tìm thấy link đăng ký Pokémon trong email.")
