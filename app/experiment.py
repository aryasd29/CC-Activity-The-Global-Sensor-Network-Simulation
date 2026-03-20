import psycopg2
from datetime import datetime

conn = psycopg2.connect(
    host="127.0.0.1",
    port="5432",
    dbname="postgres",
    user="postgres",
    password="password123"
)

cur = conn.cursor()

today = datetime.now()

for i in range(1000):
    cur.execute(
        "INSERT INTO sensor_readings VALUES (%s, %s, %s)",
        (i, 25.5, today)
    )

conn.commit()

cur.execute(
    "EXPLAIN SELECT * FROM sensor_readings WHERE recorded_at = %s",
    (today,)
)

print(cur.fetchone())