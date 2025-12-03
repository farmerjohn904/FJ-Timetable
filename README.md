
# Interactive Timetable Dashboard

This repository contains a Dash-based interactive timetable dashboard for staff scheduling.

## Features
- Filter by staff and day
- Multi-day view for selected staff
- Color-coded sessions (Teaching, Break)

## Files
- `app.py`: Main application code
- `requirements.txt`: Python dependencies
- `optimized_schedule.xlsx`: Data file

## How to Deploy on Streamlit Cloud
1. Create a GitHub repository and upload these files.
2. Go to [Streamlit Cloud](https://streamlit.io/cloud) and sign in.
3. Click **New app** and select your GitHub repo.
4. Set **Main file** to `app.py` and deploy.

Your app will be live at a public URL provided by Streamlit.

## Run Locally
```bash
pip install -r requirements.txt
python app.py
```
Access at `http://127.0.0.1:8050`.
