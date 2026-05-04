import json
import sqlite3
import time
from datetime import datetime

conn = sqlite3.connect("metrics.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS metrics (
    timestamp INTEGER,
    total_requests INTEGER,
    success_rate REAL,
    avg_response_time REAL
)
""")

with open("results.json") as f:
    data = json.load(f)

executions = data["run"]["executions"]

total = 0
success = 0
times = []

for e in executions:

   # skip non-request entries
    if "response" not in e:
        continue

    total += 1

    response = e["response"]
    code = response.get("code", 0)
    response_time = response.get("responseTime", 0)

    if isinstance(response_time, str):
        response_time = int(response_time.replace("ms", ""))

    times.append(response_time)

    if code in [200, 201]:
        success += 1

avg_time = sum(times) / len(times) if times else 0
success_rate = success / total if total else 0

cursor.execute("""
INSERT INTO metrics VALUES (?, ?, ?, ?)
""", (
    int(time.time() * 1000),   
    total,
    success_rate,
    avg_time
))

conn.commit()
conn.close()

print("Saved to database")