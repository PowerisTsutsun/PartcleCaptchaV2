import random

def make_question(shape_counts):
    question_shape = random.choice(list(shape_counts.keys()))
    question_text = f"How many {question_shape}s?"
    return question_shape, question_text
