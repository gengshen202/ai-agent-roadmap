import pandas as pd
import matplotlib.pyplot as plt
plt.rcParams["font.sans-serif"]=["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"]=False
df=pd.read_csv("top250.csv",encoding="utf-8-sig")
# print(df["类型"].head(10))

df['类型']=df['类型'].str.split()
# print(df['类型'].head(10))

df=df.explode('类型')
# print(len(df))

stats=df.groupby('类型')['评分'].agg(["mean","count"])
# print(stats.sort_values('mean',ascending=False).head(15))

big=stats[stats['count']>=10]
# print(big.sort_values("mean",ascending=False).head(10))

big = stats[stats["count"] >= 30]
# print(big.sort_values("mean", ascending=False))



# big=stats[stats["count"]>=30].sort_values("mean")
# plt.barh(big.index,big["mean"])
# plt.title(">=30平均分(横轴从8.8开始)")
# plt.xlabel("评分")
# plt.ylabel("类型")
# plt.xlim(8.8,9.0)
#
#
# plt.savefig("大于或等于30平均分.png",bbox_inches="tight")
# plt.show()

df=pd.read_csv("top250.csv",encoding="utf-8-sig")
sunmmary=pd.read_csv("top250_with_summary.csv",encoding="utf-8-sig")

merged=sunmmary.merge(df[["排名","评分"]],on="排名")
print(merged.head())

merged.to_csv("top250_with_summary.csv",index=False,encoding="utf-8-sig")