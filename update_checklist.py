import shutil
import openpyxl

src = r"D:\OneDrive\桌面\新建文件夹\AI-Agent实习规划\AI-Agent学习打卡表.xlsx"
shutil.copy2(src, src + ".bak")

wb = openpyxl.load_workbook(src)
ws = wb["22周计划"]
ws["I3"] = "✓"
ws["J3"] = "12/07–12/11 完成 250 条摘要（top250_with_summary.csv）；另做 pandas 分析报告 report.md"
wb.save(src)
print("已更新第 2 行（周次 2）：I3 = ✓，J3 已写备注")
