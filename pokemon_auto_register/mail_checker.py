# mail_checker.py
import imaplib
import email
import re

def get_latest_confirmation_link(email_address, password):
    imap = imaplib.IMAP4_SSL("imap.gmail.com")
    imap.login(email_address, password)
    imap.select("inbox")

    status, messages = imap.search(None, '(UNSEEN SUBJECT "ポケモン" FROM "pokemoncenter-online.com")')
    mail_ids = messages[0].split()
    if not mail_ids:
        return None

    latest_email_id = mail_ids[-1]
    status, msg_data = imap.fetch(latest_email_id, "(RFC822)")
    raw_email = msg_data[0][1]
    msg = email.message_from_bytes(raw_email)

    if msg.is_multipart():
        for part in msg.walk():
            if part.get_content_type() == "text/plain":
                body = part.get_payload(decode=True).decode()
                break
    else:
        body = msg.get_payload(decode=True).decode()

    match = re.search(r'(https?://[^\s]+)', body)
    return match.group(1) if match else None
