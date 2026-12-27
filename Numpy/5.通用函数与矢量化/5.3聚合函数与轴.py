'''
np.sum(),
np.mean(),平均值
np.max/min,
np.std()标准差
np.argmax()/np.argmin()返回最大/最小值的索引
axis=0,沿着行的方向操作,从而得到每一列的结果
axis=1,沿着列的方向操作,从而得到每一行的结果
'''
import numpy as np
scores = np.array([[80,90,95,100],
                   [60,65,70,75],
                   [90,95,90,95]])
print(f"全班的平均分{np.mean(scores)}")
print(f"每一门课程的平均分是：{np.mean(scores,axis=0)}")
print(f"每个同学的平均分是：{np.mean(scores,axis=1)}")
