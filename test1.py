
# print("你好，"+input("你叫什么名字？\t"))
try:
    a=int(input("请输入第一个数字"))
    b=int(input("请输入第二个数字"))
    print(a+b)
except ValueError as e:
    print(f"你输入的不是数字,错误代码{e}")
