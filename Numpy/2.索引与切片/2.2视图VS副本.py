'''Python 列表的切片会创建一个新的列表（浅拷贝）
numpy数组切片是原始数据的视图（深拷贝），修改切片会影响原始数据
这样有利于处理大规模的数据的时候节省内存'''
import numpy as np
arr = np.array([0,1,2,3,4])

#切出前三个数
arr_slice = arr[0:3]
print(f"切片:{arr_slice}")
arr_slice[0] = 999
print(f"切片修改后:{arr}")

#若想要一个独立的副本，必须显示调用.copy
arr_copy = arr[0:3].copy()
arr_copy[0] = 888
print(f"副本修改后:{arr}")