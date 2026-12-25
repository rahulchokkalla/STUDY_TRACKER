import json
import os
from datetime import datetime

FILE_NAME = "study_log.json"

def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r") as file:
        return json.load(file)

def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

def add_session(subject, minutes):
    data = load_data()
    session = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "subject": subject,
        "minutes": minutes
    }
    data.append(session)
    save_data(data)

def get_summary():
    data = load_data()
    summary = {}
    for entry in data:
        subj = entry["subject"]
        summary[subj] = summary.get(subj, 0) + entry["minutes"]
    return summary, data
