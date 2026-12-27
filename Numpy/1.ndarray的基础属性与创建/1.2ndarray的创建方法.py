'''现有数据转换，创建占位符，创建数值序列'''

import numpy as np

arr_1d = np.array([1,2,3])
arr_2d = np.array([[1,2,3],[4,5,6]])
arr_float = np.array([1,2,3],dtype='float32')

#全0数组
zeros = np.zeros((3,4))
#全1数组
ones = np.ones((2,2))
#单位矩阵
identity = np.eye(3)
#创建全为某一个数的数组
full = np.full((2,3),9.0)

#np.arange(start,stop,step)指定步长计算多少数,不包含终点
seq_arange = np.arange(0,10,2)
print(f"{seq_arange}")
#np.linspace(start,stop,num)指定数量计算步长,包含终点

seq_linspace = np.linspace(0,1,5)
print(f"{seq_linspace}")