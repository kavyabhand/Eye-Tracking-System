# Eye Tracking Quality Monitor

## Project overview
This is a lightweight Python project for simulating eye-tracking data and monitoring tracking quality in near real time.

It focuses on a simple pipeline:
1. Generate gaze samples
2. Compute quality metrics (precision, noise, data loss)
3. Classify quality (GOOD / MODERATE / POOR)
4. Log results
5. Visualize results in a Streamlit dashboard

## Features
- Random gaze data generator (`gaze_x`, `gaze_y`, `valid`)
- Real-time monitoring with a sliding window (latest 100 samples)
- Quality metrics:
	- Precision
	- Noise
	- Data loss
- Quality classification:
	- GOOD
	- MODERATE
	- POOR
- Simple recommendations:
	- `data_loss > 0.2` → Check camera visibility
	- `noise > 30` → Improve lighting conditions
	- `precision > 25` → Recalibrate eye tracker
	- otherwise → Tracking stable
- CSV logging to `logs/quality_log.csv`
- Live dashboard with key metrics and line chart

## Project structure
```text
project/
		data/
				gaze_generator.py
				session_logs.csv
		monitor/
				metrics.py
				realtime_monitor.py
				alerts.py
				quality_classifier.py
		utils/
				logger.py
		logs/
				quality_log.csv
		reports/
				session_report.json
		dashboard.py
		generate_report.py
		main.py
		requirements.txt
```

## Installation
1. Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

## How to run the generator
The generator is used by `main.py` during monitoring runs.

If you want to generate one sample manually:

```bash
python3 -c "from data.gaze_generator import generate_gaze_data; generate_gaze_data('data/session_logs.csv')"
```

## How to run the monitoring system
Run the end-to-end loop (generate + monitor + log):

```bash
python3 main.py
```

This will keep appending data and printing current quality metrics.

## How to run the dashboard
In a separate terminal, start Streamlit:

```bash
streamlit run dashboard.py
```

The dashboard shows:
- Precision
- Noise
- Data Loss
- Quality
- Recommendation
- Line chart for metrics over time

## Example output
Console output from `main.py`:

```text
Current Quality Metrics:
{'precision': 14.92,
 'data_loss': 0.08,
 'noise': 19.43,
 'quality': 'GOOD',
 'recommendation': 'Tracking stable'}
```

Example logged row in `logs/quality_log.csv`:

```text
precision,data_loss,noise,quality,recommendation,timestamp
14.92,0.08,19.43,GOOD,Tracking stable,2026-03-08 10:11:22.123456
```
