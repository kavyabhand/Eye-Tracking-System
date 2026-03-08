import random
import pandas as pd
import time
import os


def generate_gaze_data(file_path):

    x = random.randint(480, 520)
    y = random.randint(380, 420)
    valid = random.choice([1, 1, 1, 1, 0])

    row = {
        "timestamp": time.time(),
        "gaze_x": x,
        "gaze_y": y,
        "valid": valid
    }

    df = pd.DataFrame([row])

    df.to_csv(file_path, mode="a", header=False, index=False)