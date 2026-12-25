# 📚 Python Study Tracker

A simple, lightweight command-line application built in Python to log daily study sessions and track total hours spent per subject.

## ✨ Features
* **Log Study Sessions:** Record the subject name, duration (in minutes), and automatic timestamp.
* **Subject Summary:** View total minutes and hours studied, grouped by subject.
* **Persistent Storage:** Automatically saves all logs locally in a `study_log.json` file so your progress is never lost.

## 📂 Project Structure
```text
study-tracker/
├── main.py          # Main entry point & CLI menu interface
├── tracker.py       # Core logic for loading, saving, and summarizing JSON data
├── study_log.json   # Auto-generated file storing your study history
└── README.md        # Project documentation
