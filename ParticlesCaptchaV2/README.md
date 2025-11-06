# 🧩 Particles Captcha V2 — Human-Friendly Visual Challenge

An updated Flask demo that replaces the old *“glowing particle”* CAPTCHA with **large overlapping outline shapes**.  
Each challenge asks the user a simple question (e.g. *“How many triangles?”*), designed to be effortless for humans and confusing for bots.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-000?logo=flask)
![OpenCV](https://img.shields.io/badge/OpenCV-bot_tester-orange)

---

## ✨ Key Features
- 🧠 Randomized outline shapes (triangles, rectangles, circles) with overlap and half-cuts  
- 🎯 Simple human question — “Count the number of a specific shape”  
- 🧱 Modular Flask Blueprint structure  
- 🧪 Includes `tests/bot_v2.py` for OpenCV bot benchmarking  
- 🔒 Server-side answer storage with TTL and one-time use  
- 🎨 Clean dark login UI (`templates/login.html`)  

---

## 🗂 Project Structure


```
ParticlesCaptchaV2/
├─ app.py # Flask entrypoint + CAPTCHA config
├─ particle_captcha/ # CAPTCHA blueprint package
│ ├─ __init__.py
│ ├─ particle_captcha.py # image generator + verify_captcha() + dev routes
│ ├─ verify.py # separated verification logic
│ ├─ core.py / logic.py ... # internal helpers
├─ templates/
│ └─ login.html # UI template
├─ static/ # reserved for future assets
├─ tests/
│ ├─ bot_v2.py # improved OpenCV-based solver
│ └─ logs/ # optional test results
├─ requirements.txt
└─ README.md
```


---

## 🚀 Quick Start

### Windows (PowerShell)
```powershell
git clone https://github.com/<your-username>/ParticlesCaptchaV2.git
cd ParticlesCaptchaV2
python -m venv .venv
# Activate the virtual environment in PowerShell (dot-sourcing)
. .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

### macOS / Linux

```bash
git clone https://github.com/<your-username>/ParticlesCaptchaV2.git
cd ParticlesCaptchaV2

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
python3 app.py
# App: http://127.0.0.1:5000/
```

---

## 🔑 Demo Login

Use these credentials after you pass the particle CAPTCHA:

| Username | Password |
|----------|----------|
| demo     | demo123  |

If the CAPTCHA is not solved (or is wrong), login is rejected before credentials are checked.

---

## 🧮 How it works

1) The server randomly generates shapes (ovals, rectangles, triangles), a subset “glows” with yellowish color/alpha.

2) The image is served by `GET /captcha_image` with the correct answer kept server‑side and a short TTL.

3) The client fetches the image and reads the `X-Captcha-ID` response header; this ID is submitted alongside the user’s numerical guess.

4) `verify_captcha()` validates the single‑use token, checks TTL, and compares the guess against the answer within a configurable tolerance.

5) Only after a correct CAPTCHA is the username/password accepted.

---

## ⚙️ Configuration

Edit `app.py` to adjust CAPTCHA parameters:

- `CAPTCHA_TOTAL` (default 50): total particles drawn
- `CAPTCHA_GLOW_MIN`/`CAPTCHA_GLOW_MAX` (17–25): random range for glowing particles
- `CAPTCHA_TOLERANCE` (default 1): accepted error window for guesses
- `CAPTCHA_DEBUG` (False): draws debug outlines + text on the image

Change the Flask secret key for production:

```python
app.secret_key = "change-me"  # set a strong, secret value in production
```

---

## 🔌 Endpoints

- `GET /` — renders the login form and loads a fresh CAPTCHA
- `POST /login` — form handler; verifies CAPTCHA, then credentials
- `GET /captcha_image` — returns a PNG image; headers include `X-Captcha-ID` (no‑cache)
- `GET /_captcha_answer/<cid>` — development‑only helper that returns JSON `{captcha_id, answer, expires}`
	- Remove or protect this endpoint in production.

Client integration example (from `templates/login.html`):

```js
const resp = await fetch("/captcha_image", { cache: "no-store" });
document.getElementById("captcha-img").src = URL.createObjectURL(await resp.blob());
document.getElementById("captcha_id").value = resp.headers.get("X-Captcha-ID");
```

---

## 🧪 Optional: CV bot for auditing

You can estimate how “bot‑resistant” the CAPTCHA is using the helper under `tests/bot_v2.py`.

```powershell
# With the Flask app running
python .\tests\bot_v2.py
```

Notes:
- Requires OpenCV GUI support; if unavailable, it falls back to writing an image file.
- The script can compare its detected cluster count against the development‑only endpoint `/_captcha_answer/<cid>`.

---

## The bot:

Fetches a new CAPTCHA

Saves it as captcha.png

Detects shapes with OpenCV

Compares against / _captcha_answer/<cid>

Prints accuracy and error margin

Example:

Question: How many circles?
Bot detected: 5
Real answer: 6
Error: 1 (bot off by 1)

---

## 🛡️ Production Checklist

Use a strong app.secret_key

Set debug=False

Remove or secure / _captcha_answer

Use HTTPS and rate-limiting

Hash + salt passwords if connecting to real auth

---

## 🧭 Future V3 Ideas

Color-specific questions (“How many red rectangles?”)

Border-touching conditions

Animated distortion rendering

Bot accuracy benchmark mode

---

## Author

PowerisTsutsun
Flask | Python | Cybersecurity | Embedded Systems Enthusiast

---

## 📜 License

MIT License. If the repository doesn’t include a `LICENSE` file yet, you can add one with the standard MIT text.
