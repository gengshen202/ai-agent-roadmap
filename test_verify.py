import pandas as pd
from collections import Counter

df = pd.read_csv("top250.csv")

print("原始类型前3：", list(df["类型"].head(3)))

c = Counter()
for t in df["类型"]:
    for x in str(t).split(" "):
        c[x] += 1
print("Counter 剧情：", c["剧情"], " 爱情：", c["爱情"])

df["类型"] = df["类型"].str.split(" ")
df2 = df.explode("类型")
counts = df2["类型"].value_counts()
print("pandas 剧情：", counts["剧情"], " 爱情：", counts["爱情"])
print("NaN 数：", df2["类型"].isna().sum())
print("总行数 after explode：", len(df2))


# import pandas as pd


df = pd.read_csv("top250.csv")
df["年代"] = df["年代"].astype(str).str[:4].astype(int)
df["十年代"] = (df["年代"] // 10) * 10
print(df["十年代"].value_counts().sort_index())