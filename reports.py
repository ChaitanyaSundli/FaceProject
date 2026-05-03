import pandas as pd
from database import get_today_attendance, get_alerts


def export_reports():
    attendance = pd.DataFrame(get_today_attendance(), columns=["user_code", "name", "timestamp"])
    alerts = pd.DataFrame(get_alerts(1000), columns=["user_code", "note", "timestamp", "image_path"])

    attendance.to_csv("attendance.csv", index=False)
    attendance.to_excel("attendance.xlsx", index=False)
    alerts.to_csv("alerts.csv", index=False)
    alerts.to_excel("alerts.xlsx", index=False)


if __name__ == "__main__":
    export_reports()
    print("Reports exported")
