from PIL import ImageDraw
import random

def draw_shape_cluster(draw, shape, count, width, height, inside=True):
    palette = {
        "rectangle": (255, 60, 60, 255),
        "circle": (80, 180, 255, 255),
        "triangle": (60, 255, 120, 255),
    }

    for _ in range(count):
        size = random.randint(80, 150)
        color = palette[shape]
        if inside:
            x = random.randint(40, width - size - 40)
            y = random.randint(40, height - size - 40)
        else:
            x = random.randint(-int(size * 0.5), width - int(size * 0.5))
            y = random.randint(-int(size * 0.5), height - int(size * 0.5))
        if shape == "rectangle":
            draw.rectangle([(x, y), (x + size, y + size)], outline=color, width=8)
        elif shape == "circle":
            draw.ellipse([(x, y), (x + size, y + size)], outline=color, width=8)
        else:
            pts = [(x + size/2, y), (x, y + size), (x + size, y + size)]
            draw.line(pts + [pts[0]], fill=color, width=8)
