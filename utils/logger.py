import os
import csv
from datetime import datetime


LOG_COLUMNS = ["precision", "data_loss", "noise", "quality", "recommendation", "timestamp"]


def _normalize_log_file(log_file):
    if not os.path.exists(log_file):
        return

    normalized_rows = []

    with open(log_file, "r", newline="") as f:
        reader = csv.reader(f)
        rows = [row for row in reader if row]

    if not rows:
        return

    start_index = 1 if rows[0] and rows[0][0] == "precision" else 0

    for row in rows[start_index:]:
        if len(row) < 5:
            continue

        if len(row) == 5:
            precision, data_loss, noise, quality, timestamp = row
            recommendation = "Tracking stable"
            normalized_rows.append([precision, data_loss, noise, quality, recommendation, timestamp])
            continue

        normalized_rows.append(row[:6])

    with open(log_file, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(LOG_COLUMNS)
        writer.writerows(normalized_rows)


def log_metrics(metrics):

    os.makedirs("logs", exist_ok=True)

    log_file = "logs/quality_log.csv"
    _normalize_log_file(log_file)

    row_data = {
        "precision": metrics.get("precision", 0.0),
        "data_loss": metrics.get("data_loss", 0.0),
        "noise": metrics.get("noise", 0.0),
        "quality": metrics.get("quality", "MODERATE"),
        "recommendation": metrics.get("recommendation", "Tracking stable"),
        "timestamp": datetime.now(),
    }

    write_header = not os.path.exists(log_file)
    with open(log_file, "a", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=LOG_COLUMNS)
        if write_header:
            writer.writeheader()
        writer.writerow(row_data)