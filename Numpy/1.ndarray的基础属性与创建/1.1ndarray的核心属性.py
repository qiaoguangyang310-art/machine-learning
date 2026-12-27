'''
1.ndim:数组的维度（秩）
2.shape:数组的形态（几行几列）
3.size:数组中元素的总个数
4.dtype：数组中元素的数据类型
'''

import numpy as np
data =np.array([[1,2,3],[4,5,6]])
print("---数组信息---")
print(f"数组内容:\n{data}")
print(f"数组维度:\n{data.ndim}")
print(f"数组形态:\n{data.shape}")
print(f"元素总数:\n{data.size}")
print(f"数据类型:\n{data.dtype}")
