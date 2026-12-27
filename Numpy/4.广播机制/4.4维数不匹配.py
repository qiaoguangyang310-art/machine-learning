import numpy as np

a = np.ones((4,3))
b = np.array([1,2,3,4])
try:
    print(f"{a+b}")
except ValueError as e:
    print(f"错误信息：{e}")