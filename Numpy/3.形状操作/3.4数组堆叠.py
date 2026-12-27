#np.vstack():垂直堆叠，按照行去拼，增加行数，
#np.hstack():水平堆叠，按照列去拼，增加列数

import numpy as np
a = np.array([1,1,1])
b = np.array([2,2,2])
v_stack = np.vstack((a,b))
h_stack = np.hstack((a,b))

print(f"垂直堆叠：\n{v_stack}")
print(f"水平堆叠：{h_stack}")