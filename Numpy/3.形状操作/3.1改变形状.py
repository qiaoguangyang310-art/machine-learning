import numpy as np
a = np.arange(12)
print(f"原始数组:\n{a}")

b = a.reshape(3,4)
print(f"改变形状后的数组:\n{b}")

#12个数据，想要4行，列数让numpy去算
#reshape返回的是视图
c = a.reshape(4,-1)
print(f"改变形状后的数组:\n{c}")
