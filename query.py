import sqlite3

conn = sqlite3.connect("movies.db")
cur = conn.cursor()

cur.execute("SELECT rank, title, score FROM movies WHERE score >= 9.5 ORDER BY score DESC")

for row in cur.fetchall():
    print(row)

conn.close()
