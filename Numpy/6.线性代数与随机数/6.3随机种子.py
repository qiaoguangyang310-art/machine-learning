'''计算机所计算的随机数是伪随机数，是根据一个随机种子来计算的，如果随机种子一样那么随机数一样'''
import numpy as np
np.random.seed(42)
print(np.random.rand(3))
np.random.seed(42)
print(np.random.rand(3))