import pandas as pd
from monitor.metrics import compute_precision, compute_data_loss, compute_noise
from monitor.alerts import check_quality_alert
from monitor.quality_classifier import classify_quality
from utils.logger import log_metrics


def monitor_stream(file_path, window_size=100):

    try:
        df = pd.read_csv(file_path)
    except Exception as e:
        print("CSV read error:", e)
        return None

    if df.empty:
        print("No gaze data yet")
        return None

    window = df.tail(window_size)

    precision = compute_precision(window)
    loss = compute_data_loss(window)
    noise = compute_noise(window)

    metrics = {
        "precision": precision,
        "data_loss": loss,
        "noise": noise
    }

    # classify overall quality
    quality = classify_quality(metrics)
    metrics["quality"] = quality

    # log results
    log_metrics(metrics)

    # trigger alerts if needed
    check_quality_alert(metrics)

    return metrics