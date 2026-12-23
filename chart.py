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
plt.savefig("scores_dist.png")
print("图画完了")


years=[int(i["年代"][:4])for i in rows]   #吧rows里面属于年代的数据前四位拿出来转为int整形，纯为变量
plt.figure()    #打开一个新文件
plt.hist(years,bins=20)  # 把一个箱子切成20份
plt.title("豆瓣top250 年代分布")  #标题是双引号里的内容
plt.xlabel("年份") #横轴标签是电影数量
plt.ylabel("电影数量")  #纵轴标签是电影数量
plt.savefig("year_dist.png") #给新文件命名
# print("第二张ok")  #打印ok


from collections import Counter  #导入包里面指定的函数

counter=Counter()  #调用函数
for i in rows:   #把rows给到i
    for t in i["类型"].split(" "):   #循环拿到类型数据，然后从空格的地方切分成n个数据
        counter[t]+=1  #t这个类型的数加1


top10= counter.most_common(10)  # 统计最常见的十个参数存为变量

names=[t[0]for t in top10]  #拿到他的名字 因为下标是从0开始
counts=[t[1]for t in top10] #拿到他出现的数量

plt.figure()  #重新创建一个新画布
plt.barh(names,counts)  #创建条形如，写入名字和出现的频率
plt.title("top250 类型分布 top10")  #创建标题
plt.xlabel("电影数量")#x轴是电影数量
plt.savefig("type_dist.png")  #把当前的画布保存，图片名，
# print("三ok")#打印ok

