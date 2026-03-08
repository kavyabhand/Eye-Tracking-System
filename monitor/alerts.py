alert_counter = 0


def check_quality_alert(metrics):

    global alert_counter

    if metrics["quality"] == "POOR":
        alert_counter += 1
    else:
        alert_counter = 0

    if alert_counter >= 3:
        print("⚠ Persistent tracking issue detected")
        print("Recommendation: Recalibrate eye tracker")