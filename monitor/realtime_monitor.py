import pandas as pd
from pandas.errors import EmptyDataError
from monitor.metrics import compute_precision, compute_data_loss, compute_noise
from monitor.alerts import check_quality_alert, get_recommendation
from monitor.quality_classifier import classify_quality
from utils.logger import log_metrics


def monitor_stream(file_path, window_size=100):
    required_columns = ["gaze_x", "gaze_y", "valid"]

    try:
        df = pd.read_csv(file_path)
    except FileNotFoundError:
        print("No gaze data file found yet")
        return None
    except EmptyDataError:
        print("Gaze data file is empty")
        return None
    except Exception as e:
        print("CSV read error:", e)
        return None

    if df.empty:
        print("No gaze data yet")
        return None

    if not set(required_columns).issubset(df.columns):
        print("Missing required columns in gaze data")
        return None

    # Keep only clean numeric rows for a stable rolling analysis.
    cleaned = df[required_columns].copy()
    cleaned["gaze_x"] = pd.to_numeric(cleaned["gaze_x"], errors="coerce")
    cleaned["gaze_y"] = pd.to_numeric(cleaned["gaze_y"], errors="coerce")
    cleaned["valid"] = pd.to_numeric(cleaned["valid"], errors="coerce")
    cleaned = cleaned.dropna()

    if cleaned.empty:
        print("No valid gaze samples available")
        return None

    window = cleaned.tail(window_size)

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
    metrics["recommendation"] = get_recommendation(metrics)

    # log results
    log_metrics(metrics)

    # trigger alerts if needed
    check_quality_alert(metrics)

    return metrics