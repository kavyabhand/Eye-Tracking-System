import numpy as np


def compute_precision(df):

    if len(df) < 2:
        return 0.0

    x_std = df["gaze_x"].std()
    y_std = df["gaze_y"].std()

    return float((x_std**2 + y_std**2)**0.5)


def compute_data_loss(df):

    if len(df) == 0:
        return 0.0

    valid_samples = df["valid"].sum()
    total_samples = len(df)

    return float(1 - (valid_samples / total_samples))


def compute_noise(df):

    if len(df) < 2:
        return 0.0

    dx = df["gaze_x"].diff().dropna()
    dy = df["gaze_y"].diff().dropna()

    distances = (dx**2 + dy**2)**0.5

    return float(distances.mean())