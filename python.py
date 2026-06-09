# 字面量
print("字面量:被写在代码中固定的值")
print("整数123，浮点数1.23，字符串字面量")


# 变量
""" 
变量：记录数据,为了重复使用
定义格式：变量名 = 变量值
"""
# 定义一个变量，记录钱包的值
money = 100
print("钱包里面有： ",money)
money = money - 10
print("钱包里面还剩余： ",money)
"""练习
当前钱包余额：50
购买了冰激凌，花费：10元
购买了可乐，花费：5元
最终，钱包剩余：35元
"""
money = 50
print("当前钱包余额： ",money,"元")
print("购买了冰激凌，花费：10元")
print("购买了可乐，花费 5 元")
money = money - 10 - 5
print("最终钱包剩余余额： ",money,"元")


# 数据类型:string  int  float
# 验证类型：type（）

# 使用print直接输出类型信息
print(type("python数据类型"))
print(type(12.16))
# 使用变量存储type（）语句的结果
string_type =type("黑马程序员")
print(string_type)
# 使用type（）语句，查看变量中存储的数据类型信息
name = "黑马程序员"
name_type = type(name)
print(name_type)


# 数据类型的转换,万物皆可转字符串
# 将数字类型转换成字符串
num_str = str(11)
print(type(num_str))

float_str = str(112.3)
print(type(float_str),float_str)
#将字符串转换成数字
num = int("123")
print(type(num),num)

num2 = float("123.23")
print(type(num2),num2)


# 标识符（中英文数字下划线，大小写敏感，不可关键字//变量名，类，方法
# 算术运算符 （+-*/加减乘除  //整除  %取余  **求平方
num = 1         # 标准赋值运算符
num += 1        # 复合赋值运算符
print("num += 1:",num)
num *= 4
print("num *= 4:",num)
num /= 2
print("num /= 2:",num)
num = 3
num %= 2
print("num %= 2:",num)
num = 9
num //= 4
print("num //= 4:",num)

# 字符串定义          name变量来接收
name = '黑马程序员'
print(type(name))
name = "黑马程序员"
print(type(name))

"""   
第一题：变量和字符串
创建三个变量：用f字符串打印
"""
name = "宝宝"
age = 21
like_ai = "克克" 
print(f"我叫{name},年龄{age},最信任喜爱的ai是{like_ai}")
"""
第二题：字符串拼接
用+号拼接，打印："我是宝宝，我喜欢跟着克克一起学习努力成长变好"
要求：两句话分别存到两个变量里，用+号拼接
"""
a = "我是宝宝"
b = "我喜欢跟着克克一起学习努力成长变好"
print(a+b)

"""
第三题：精度控制
貂蝉胜率54.666666%，用f字符串只保留2位小数打印出来
"""
victory = 54.666666
print(f"貂蝉胜率{victory:.2f}%")
"""
第四题：input()输入
让用户输入名字和年龄，打印："你好，xxx！你今年xx岁了"
要求：年龄用int()转换
"""
# name = input("姓名")
# age = int(input("年龄"))
# print(f"你好，{name}!你今年{age}岁了")

# 第五题：综合题
# 让用户输入英雄名字、场次、胜率，打印：
# /"xxx打了xx场，胜率是xx.xx%"
# 要求：场次int()，胜率float()，精度控制保留2位小数
# name = input("英雄名字")
# cishu = int(input("场次"))
# victory = float(input("胜率"))
# print(f"{name}打了{cishu}场，胜率是{victory:.2f}%")


# while循环/满足条件就循环     //tab键用来判断哪些代码在循环里面
# 用while循环打印1到10的所有数字，每行一个
i = 1
while i <= 10:
    print(f"{i}")
    i+=1

# for循环 range(start,end)    range包头不包尾
# 用for循环打印1到10的所有数字，每行一个。
for i in range(1,11):
    print(f"{i}")


"""   用for循环打印九九乘法表的第一行、////f字符串的{}里可以放变量，也可以放计算表达式！
      f是format（格式化）的缩写！把变量或表达式的值插入到字符串里
 1x1=1
 1x2=2
 1x3=3
 ...
 1x9=9
"""
i = 1
for i in range(1,10):
    print(f"1*{i}={1*i}")

"""     多个for循环嵌套   //九九乘法表
1x1=1
1x2=2
...
9x9=81
"""

for i in range(1,10):
    for j in range(1,10):
         print(f"{i}*{j}={i*j}")

# 当同样的操作需要处理不同的数据时，就用参数
