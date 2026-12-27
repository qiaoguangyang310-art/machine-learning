'''
np.where()是矢量化版本的 if x else y
np.where(condition,x,y)
'''
import numpy as np
arr = np.array([-5,18,2,-2])
result = np.where(arr<0,0,arr)
print(result)
