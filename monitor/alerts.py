alert_counter = 0


def get_recommendation(metrics):
    if metrics["data_loss"] > 0.2:
        return "Check camera visibility"
    if metrics["noise"] > 30:
        return "Improve lighting conditions"
    if metrics["precision"] > 25:
        return "Recalibrate eye tracker"
    return "Tracking stable"


def check_quality_alert(metrics):

    global alert_counter

    if metrics["quality"] == "POOR":
        alert_counter += 1
    else:
        alert_counter = 0

    if alert_counter >= 3:
        print("⚠ Persistent tracking issue detected")
        print(f"Recommendation: {metrics.get('recommendation', 'Recalibrate eye tracker')}")