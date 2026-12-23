import csv
from llm import chat
import config

rows=[]
with open("top250.csv","r",encoding="utf-8-sig")as f:
    reader=csv.DictReader(f)
    for row in reader:
        rows.append(row)

print(len(rows))
print(rows[0])


with open ("top250_with_summary.csv","w",encoding="utf-8-sig",newline="")as f:
    write=csv.writer(f)
    write.writerow(["排名","片名","导演","年代","类型","摘要"])
    # for row,answer in results:
    #     # print(row)
    #     # print(answer)
    #     # print("write 的类型是:", type(write), "值是:", write)
    #     write.writerow([row["排名"],row["片名"],row["导演"],row["年代"],row["类型"],answer])

    for row in rows:
        prompt = f"用一句话介绍电影{row['片名']}.导演：{row['导演']},{row['年代']}年上映,类型{row['类型']},不超过四十字"
        answer = chat([{"role": "user", "content": prompt}])
        write.writerow([row["排名"], row["片名"], row["导演"], row["年代"], row["类型"], answer])
        f.flush()
        print(row['片名'],answer)

