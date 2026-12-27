'''0:2:索引从0到1，左闭右开不包含2'''

import numpy as np

#创建一个3行4列的数组 
#arange只有stop是必须的，start和step都是可选择的
data = np.arange(12).reshape(3,4)
print(f"{data}")

#单个元素索引
print(f"第二行第三列的元素:{data[1,2]}")

#获取单行或单列
print(f"第一行：{data[0,:]}")
print(f"第一行：{data[0]}")
print(f"第一列：{data[:,0]}")

#切片区域
print(f"{data[0:2,1:3]}")