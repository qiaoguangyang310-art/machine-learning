import numpy as np
a = np.ones((4,3))
print(f"原始数组:\n{a}")   
b = np.arange(3)
print(f"一维数组:\n{b}")
result = a + b
print(f"广播机制:\n{result}") 
