import numpy as np

arr = np.array([1.9,2.5,3.7])
print(f"原始类型:{arr.dtype}")

arr_int = arr.astype(np.int32)
print(f"{arr_int}")
print(f"转换以后:{arr_int.dtype}")

