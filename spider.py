import time
import requests
from bs4 import BeautifulSoup
import csv

headers = {
    "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36"
}

all_names = []

for start in range(0, 250, 25):
    url = f"https://movie.douban.com/top250?start={start}"
    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    for item in soup.select("ol.grid_view div.item"):
        all_names.append(item.select_one("span.title").get_text(strip=True))

    print(f"start={start} 抓完，累计 {len(all_names)} 条")
    time.sleep(1)

print("总数：", len(all_names))

with open("top250.csv","w",newline="",encoding="utf-8")as f:
    writer=csv.writer(f)
    writer.writerow(["排名","片名"])
    for i,name in enumerate(all_names,1):
        writer.writerow([i,name])

print("ok")