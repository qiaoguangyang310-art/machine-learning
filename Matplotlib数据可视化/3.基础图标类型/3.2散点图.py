'''
散点图(Scatter Plot)
ax.scatter(x,y)
s:点的大小
alpha：透明度（0~1）
c：颜色，可以传入一个数组来实现按照数值大小上色（颜色映射）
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
ax.scatter(x,y_scatter,color='blue',alpha = 0.6,s=50)
ax.set_title("2.Scatter Plot (Correlation)")
plt.show()