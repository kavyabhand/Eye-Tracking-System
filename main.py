import time

from monitor.realtime_monitor import monitor_stream
from generate_report import generate_report
from data.gaze_generator import generate_gaze_data


def main():

    file_path = "data/session_logs.csv"

    for i in range(20):

        generate_gaze_data(file_path)

        metrics = monitor_stream(file_path)

        print("\nCurrent Quality Metrics:")
        print(metrics)

        time.sleep(1)


if __name__ == "__main__":
    main()