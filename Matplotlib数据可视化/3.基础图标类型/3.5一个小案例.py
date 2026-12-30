import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(0,10,50)
y_trend = 2*x+1
y_scatter = y_trend + np.random.normal(0,2,50)#加上噪点的散点数据
categories = ['A','B','C','D']
values = [15,30,45,10]
dist_data = np.random.normal(0,1,1000)#正态分布数据


fig,axs = plt.subplots(nrows=2,ncols=2,figsize=(10,8))
#把axs展平成一维列表，如果不展平的话只能写这样子写axs[1,0]，会很麻烦
ax1,ax2,ax3,ax4 = axs.flatten()

#子图1：折线图
ax1.plot(x,y_trend,color='tab:red')
ax1.set_title("Line:Trend")
ax1.set_ylabel("Value")

#子图2：散点图
ax2.scatter(x,y_scatter,color="red",alpha=0.5)
ax2.set_title("Scatter:Correlation")

#子图3：柱状图
ax3.bar(categories,values,color='orange')
ax3.set_title("Bar:Categories")

#子图4：直方图
ax4.hist(dist_data,bins=30,color='purple')
ax4.set_title("Hist:Distribution")
#可以自动调节子图问题，间距等，防止文字重叠
plt.tight_layout()
plt.show()