from flask import current_app
import time
from .utils import get_captcha, _CAPTCHA_STORE

def verify_captcha(form):
    cid = (form.get("captcha_id") or "").strip()
    guess_raw = (form.get("guess") or "").strip()

    record = _CAPTCHA_STORE.pop(cid, None)
    if not record or record["expires"] < time.time():
        return False, "CAPTCHA expired. Please refresh and try again."

    try:
        guess = int(guess_raw)
    except ValueError:
        return False, "Please enter a valid number."

    if abs(guess - record["answer"]) <= current_app.config.get("CAPTCHA_TOLERANCE", 1):
        return True, "CAPTCHA passed."
    return False, f"Incorrect answer. Expected {record['answer']}."
