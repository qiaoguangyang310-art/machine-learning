'''
直方图（Histogram）
ax.hist(x)
'''
import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(0,10,50)
y_trend = 2*x+1
y_scatter = y_trend + np.random.normal(0,2,50)#加上噪点的散点数据
categories = ['A','B','C','D']
values = [15,30,45,10]
dist_data = np.random.normal(0,1,1000)#正态分布数据

fig,ax = plt.subplots(figsize=(6,4))
ax.hist(dist_data,bins=30,color='purple',alpha=0.7)
ax.set_title("4. Histogram (Distribution)")
plt.show()