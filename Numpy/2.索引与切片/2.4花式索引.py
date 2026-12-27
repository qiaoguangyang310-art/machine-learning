'''为了提取不连续的行和列，
花式索引返回的是副本（copy）而不是视图。
'''
import numpy as np
arr = np.zeros((10,3))
print(f"原始数组:\n{arr}")

#给每一行赋值为行号
for i in range(10):
    arr[i] = i
print(f"赋值后的数组:\n{arr}")

#只要第1，5，7行传入一个列表作为索引
indices = [1,5,7]
selected_rows = arr[indices]
print(f"选中的行:\n{selected_rows}")