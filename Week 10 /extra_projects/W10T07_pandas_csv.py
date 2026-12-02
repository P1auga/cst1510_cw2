import sqlite3

import pandas as pd

DB = "lab_week9.db"
CSV = "sample_incidents.csv"

ROWS = [
    (1, "High", "Phishing", "Open", "User clicked a phishing link in email"),
    (2, "Critical", "Ransomware", "Contained", "Ransomware blocked on file server"),
    (3, "Low", "Policy", "Closed", "Laptop left unlocked at a desk"),
]


def write_csv(path=CSV):
    df = pd.DataFrame(
        ROWS, columns=["incident_id", "severity", "category", "status", "description"]
    )
    df.to_csv(path, index=False)


if __name__ == "__main__":
    write_csv()

    incidents = pd.read_csv(CSV)
    print(incidents)

    conn = sqlite3.connect(DB)
    incidents.to_sql("cyber_incidents", conn, if_exists="replace", index=False)

    back = pd.read_sql("SELECT * FROM cyber_incidents", conn)
    print(back)
    conn.close()