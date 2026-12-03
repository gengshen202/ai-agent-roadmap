import sqlite3
import csv

conn = sqlite3.connect("movies.db")

cur = conn.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS movies (rank INTEGER, title TEXT, score REAL)")
cur.execute("DELETE FROM movies")
with open("top250.csv", encoding="utf-8-sig") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:

        cur.execute("INSERT INTO movies VALUES (?, ?, ?)", row)

conn.commit()
conn.close()
print("导入完成")