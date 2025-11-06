from PIL import Image, ImageDraw
import random, time, secrets
from .core import draw_shape_cluster
from .logic import make_question
from .utils import store_captcha

def generate_captcha(mode="adaptive"):
    width, height = 400, 300
    difficulty = "medium"
    shapes = ["rectangle", "circle", "triangle"]

    # base counts
    shape_counts = {s: random.randint(2, 6) for s in shapes}
    question_shape, question_text = make_question(shape_counts)

    # create blank image
    img = Image.new("RGBA", (width, height), (235, 235, 235, 255))
    draw = ImageDraw.Draw(img, "RGBA")

    # draw “real” answer shapes fully visible
    draw_shape_cluster(draw, question_shape, shape_counts[question_shape], width, height, inside=True)
    # draw clutter
    for s in shapes:
        draw_shape_cluster(draw, s, random.randint(4, 10), width, height, inside=False)

    captcha_id = secrets.token_hex(8)
    meta = {
        "answer": shape_counts[question_shape],
        "question": question_text,
        "shape_counts": shape_counts,
        "created": time.time(),
        "difficulty": difficulty,
    }

    store_captcha(captcha_id, meta)
    return captcha_id, img.convert("RGB"), meta
