import pandas as pd


df=pd.read_csv("top250.csv")
# print(df.head(10))
# print(df.shape)

top10=df.sort_values("评分",ascending=False).head(10)
# print(top10[["排名","片名","评分"]])

df["年代"]=df["年代"].astype(str).str[:4].astype(int)
df["十年代"]=(df["年代"]//10)*10
avg=df.groupby("十年代")["评分"].mean()
# print(avg)

count=df.groupby("十年代").size()
avg=df.groupby("十年代")["评分"].mean()
result=pd.DataFrame({"电影数":count,"平均分":avg})
# print(result)


df["类型"]=df["类型"].str.split(" ")
df2=df.explode("类型")
count2=df2["类型"].value_counts()
print(count2.head(10))