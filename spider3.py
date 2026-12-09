import csv
import requests
import time
from bs4 import BeautifulSoup

qingqiutou={"user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0"}

names=[]
pinfens=[]
daoyans=[]
nianfens=[]
renshus=[]
leixing=[]

for i in range(0,250,25):
    url=f"https://movie.douban.com/top250?start={i}&filter="
    r=requests.get(url=url,headers=qingqiutou)
    resp=BeautifulSoup(r.text,"html.parser")
    for e in resp.select("ol.grid_view div.item"):
        p = e.select_one("div.bd p").get_text(separator="\n", strip=True)
        lines = p.split("\n")

        year = lines[1].split("/")[0].strip()
        director = lines[0].split("主演:")[0].replace("导演:", "").strip()
        star_box = e.select_one("span.rating_num").parent
        people = star_box.select("span")[-1].get_text(strip=True)

        leixing.append(lines[1].split("/")[2].strip())
        renshus.append(people.replace("人评价", ""))
        nianfens.append(year)
        daoyans.append(director)
        names.append(e.select_one("span.title").get_text(strip=True))
        pinfens.append(e.select_one("span.rating_num").get_text(strip=True))

    print(f"目前在{i}")
    time.sleep(1)

with open("top250.csv","w",newline="",encoding="utf-8-sig") as f:
     write=csv.writer(f)
     write.writerow(["排名","片名","评分","导演","年代","评价人数",'类型'])
     for i, (Aname, Bpingfen, Cdaoyan, Dnianfen, Erenshu,Fleixing) in enumerate(zip(names, pinfens, daoyans, nianfens, renshus,leixing), 1):
         write.writerow([i, Aname, Bpingfen, Cdaoyan, Dnianfen, Erenshu,Fleixing])

print("ok")
