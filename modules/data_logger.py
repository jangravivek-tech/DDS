# modules/data_logger.py
# Member 4 Responsibility: Session History Logging to CSV

import os
import pandas as pd
from datetime import datetime

DATA_FILE = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "data", "history.csv"))


def init_history_file():
    """Ensures data/history.csv exists with proper column headers."""
    os.makedirs(os.path.dirname(DATA_FILE), exist_ok=True)
    if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
        df = pd.DataFrame(columns=[
            "Timestamp",
            "Duration_Seconds",
            "Total_Blinks",
            "Total_Yawns",
            "Total_Alerts",
            "Max_Fatigue_Score",
            "Final_Status"
        ])
        df.to_csv(DATA_FILE, index=False)
        print(f"[+] Initialized history log at: {DATA_FILE}")


def log_session_data(duration_sec, blinks, yawns, alerts, max_fatigue, final_status):
    """
    Appends the summary of a monitoring session into history.csv.
    """
    init_history_file()
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    new_entry = pd.DataFrame([{
        "Timestamp": timestamp,
        "Duration_Seconds": round(duration_sec, 1),
        "Total_Blinks": int(blinks),
        "Total_Yawns": int(yawns),
        "Total_Alerts": int(alerts),
        "Max_Fatigue_Score": float(max_fatigue),
        "Final_Status": final_status
    }])

    new_entry.to_csv(DATA_FILE, mode='a', header=False, index=False)
    print(f"[+] Session logged to CSV -> Alerts: {alerts}, Yawns: {yawns}, Blinks: {blinks}")


def get_session_history():
    """Reads and returns the trip history DataFrame."""
    init_history_file()
    try:
        df = pd.read_csv(DATA_FILE)
        return df
    except Exception as e:
        print(f"[-] Error reading history: {e}")
        return pd.DataFrame()
