import time
_CAPTCHA_STORE = {}
_TTL_SECONDS = 180

def store_captcha(captcha_id, meta):
    meta["expires"] = time.time() + _TTL_SECONDS
    _CAPTCHA_STORE[captcha_id] = meta

def get_captcha(captcha_id):
    return _CAPTCHA_STORE.get(captcha_id)
