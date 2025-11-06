# particle_captcha/__init__.py
from flask import Blueprint, send_file
import io
from .generator import generate_captcha
from .verify import verify_captcha

bp = Blueprint("particle_captcha", __name__)

@bp.route("/captcha_image")
def captcha_image():
    captcha_id, img, meta = generate_captcha(mode="adaptive")

    buf = io.BytesIO()
    img.save(buf, "PNG")
    buf.seek(0)

    resp = send_file(buf, mimetype="image/png")
    resp.headers["X-Captcha-ID"] = captcha_id
    resp.headers["X-Captcha-Question"] = meta["question"]
    resp.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    return resp
