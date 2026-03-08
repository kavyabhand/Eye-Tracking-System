import pandas as pd
import json
import os

from monitor.metrics import compute_precision, compute_data_loss, compute_noise
from monitor.quality_classifier import classify_quality


def generate_report(file_path):

    df = pd.read_csv(file_path)

    precision = compute_precision(df)
    loss = compute_data_loss(df)
    noise = compute_noise(df)

    metrics = {
        "precision": precision,
        "data_loss": loss,
        "noise": noise
    }

    quality = classify_quality(metrics)

    recommendation = "None"

    if quality == "POOR":
        recommendation = "Recalibrate eye tracker"

    report = {
        "precision": precision,
        "data_loss": loss,
        "noise": noise,
        "quality": quality,
        "recommendation": recommendation
    }

    os.makedirs("reports", exist_ok=True)

    with open("reports/session_report.json", "w") as f:
        json.dump(report, f, indent=4)

    print("\nSession Quality Report")
    print(report)

    return report