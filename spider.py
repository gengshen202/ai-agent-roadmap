import time
import requests
from bs4 import BeautifulSoup
import csv

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

all_names = []
all_scores = []

for start in range(0, 250, 25):
    url = f"https://movie.douban.com/top250?start={start}"
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    for item in soup.select("ol.grid_view div.item"):
        all_names.append(item.select_one("span.title").get_text(strip=True))
        all_scores.append(item.select_one("span.rating_num").get_text(strip=True))

    print(f"start={start} 抓完，累计 {len(all_names)} 条")
    time.sleep(1)

with open("top250.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["排名", "片名", "评分"])
    for i, (name, score) in enumerate(zip(all_names, all_scores), 1):
        writer.writerow([i, name, score])

print("总数：", len(all_names))
print("ok")