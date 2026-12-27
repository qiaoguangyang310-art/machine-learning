'''按照某一个条件提取数，先生成一个全是true/false的mask
盖在数组上，只保留true的部分'''

import numpy as np
data = np.array([[1,2,3],[4,5,6],[7,8,9]])
mask = data > 5
print(f"{mask}")

result = data[mask]
#或者也可以写data[data>5]
#布尔索引会把数据展开成一维数据
print(f"{result}")

#按照条件赋值
data[data>5] = 0
print(f"赋值以后的数组：\n{data}")