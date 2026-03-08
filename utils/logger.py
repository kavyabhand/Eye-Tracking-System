import pandas as pd
import os
from datetime import datetime


def log_metrics(metrics):

    os.makedirs("logs", exist_ok=True)

    log_file = "logs/quality_log.csv"

    metrics["timestamp"] = datetime.now()

    df = pd.DataFrame([metrics])

    if not os.path.exists(log_file):
        df.to_csv(log_file, index=False)
    else:
        df.to_csv(log_file, mode="a", header=False, index=False)