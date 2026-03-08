def classify_quality(metrics):

    precision = metrics["precision"]
    noise = metrics["noise"]
    loss = metrics["data_loss"]

    if precision < 30 and noise < 50 and loss < 0.05:
        return "GOOD"

    if precision < 80 and noise < 120:
        return "MODERATE"

    return "POOR"