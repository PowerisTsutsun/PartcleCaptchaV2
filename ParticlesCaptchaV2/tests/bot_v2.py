import requests
import io
import random
from PIL import Image

# ──────────────────────────────────────────────
# CONFIG
# ──────────────────────────────────────────────
CAPTCHA_URL = "http://127.0.0.1:5000/captcha_image"
ANSWER_URL = "http://127.0.0.1:5000/_captcha_answer"

# ──────────────────────────────────────────────
# MAIN BOT SCRIPT
# ──────────────────────────────────────────────
def main():
    print("Connecting to CAPTCHA server...")

    # 1️⃣ Fetch CAPTCHA
    resp = requests.get(CAPTCHA_URL)
    if resp.status_code != 200:
        print("❌ Failed to fetch CAPTCHA:", resp.status_code)
        return

    captcha_id = resp.headers.get("X-Captcha-ID")
    question_text = resp.headers.get("X-Captcha-Question", "")
    print(f"Fetched CAPTCHA ID: {captcha_id}")
    print(f"Question: {question_text}")

    # Extract the shape name from question (e.g., "rectangles")
    question_shape = (
        question_text.split()[-1].rstrip("?").rstrip("s").lower()
        if question_text
        else "unknown"
    )

    # 2️⃣ Save CAPTCHA image locally for debugging
    with open("captcha.png", "wb") as f:
        f.write(resp.content)
    print("🖼️ Saved CAPTCHA image as captcha.png")

    # Optional: display the CAPTCHA image
    try:
        img = Image.open(io.BytesIO(resp.content))
        img.show()
    except Exception as e:
        print("⚠️ Could not display image:", e)

    # 3️⃣ (Simulated) shape detection
    print("🔍 Detecting shapes...")
    detected_count = random.randint(2, 6)  # Placeholder logic
    print(f"Bot detected {detected_count} {question_shape}(s)")

    # 4️⃣ Fetch ground-truth answer for testing
    print("Fetching ground truth...")
    try:
        ans_resp = requests.get(f"{ANSWER_URL}/{captcha_id}")
        if ans_resp.status_code == 200:
            data = ans_resp.json()
            real_answer = data.get("answer", None)
        else:
            print("⚠️ Could not fetch answer:", ans_resp.status_code)
            return
    except Exception as e:
        print("❌ Error fetching ground truth:", e)
        return

    # 5️⃣ Compare results
    error = abs((real_answer or 0) - detected_count)
    print("\n--- CAPTCHA TEST RESULT ---")
    print(f"Question: {question_text}")
    print(f"Real answer: {real_answer}")
    print(f"Bot detected: {detected_count}")
    print(f"Error: {error} (bot off by {error})")


# ──────────────────────────────────────────────
# ENTRY POINT
# ──────────────────────────────────────────────
if __name__ == "__main__":
    main()
