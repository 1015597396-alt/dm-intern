a=input("请输入身高（cm）：")
b=input("请输入体重（千克）：")
name=input("请输入姓名：")
c=float(a)/100
d=float(b)
e=d/(c**2)
print(f" {name} 的BMI值为：{e:.1f}")
print("参考范围：18.5~23.9为正常")