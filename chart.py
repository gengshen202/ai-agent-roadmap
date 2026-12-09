import matplotlib.pylab as plt
import csv

rows= list(csv.DictReader(open("top250.csv",encoding="utf-8-sig")))
scores=[float(r["评分"])for r in rows]

plt.rcParams["font.sans-serif"]=["SimHei"]
plt.rcParams["axes.unicode_minus"]=False

plt.title("豆瓣top250 评分分布")
plt.xlabel("评分")
plt.ylabel("电影数量")

plt.hist(scores,bins=10)
plt.savefig("scores_ditst.png")
print("图画完了")


years=[int(i["年代"][:4])for i in rows]
plt.figure()
plt.hist(years,bins=20)
plt.title("豆瓣top250 年代分布")
plt.xlabel("年份")
plt.ylabel("电影数量")
plt.savefig("year_dist.png")
print("第二张ok")


from collections import Counter

counter=Counter()
for i in rows:
    for t in i["类型"].split(" "):
        counter[t]+=1


top10= counter.most_common(10)
names=[t[0]for t in top10]
counts=[t[1]for t in top10]

plt.figure()
plt.barh(names,counts)
plt.title("top250 类型分布 top10")
plt.xlabel("电影数量")
plt.savefig("type_dist.png")
print("三ok")