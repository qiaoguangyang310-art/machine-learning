'''
折线图(Line plot)
ax.plot(x,y)
linestyle('-'实线，'--'虚线,':'点线)
marker数据点标记('o'圆点，'s'方块，'^'三角）
'''
import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(0,10,50)
y_trend = 2*x+1
y_scatter = y_trend + np.random.normal(0,2,50)#加上噪点的散点数据
categories = ['A','B','C','D']
values = [15,30,45,10]
dist_data = np.random.normal(0,1,1000)#正态分布数据

fig,ax = plt.subplots(figsize=(6,3))
ax.plot(x, y_trend, linestyle='--', marker='o', color='green',label='Trend')
ax.set_title("1.Line Plot (Trend)")
ax.legend()
plt.show()
