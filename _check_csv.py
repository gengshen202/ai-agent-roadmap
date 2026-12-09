import csv
import sys

rows = list(csv.DictReader(open('top250_with_summary.csv', encoding='utf-8-sig')))
print('行数:', len(rows))
print('----- 抽查 -----')
for i in (0, 1, 124, 249):
    r = rows[i]
    print(f"[{r['排名']}] {r['片名']} | {r['导演'][:16]} | {r['年代']} | {r['类型']}")
    print('   摘要:', r['摘要'])
    print()
