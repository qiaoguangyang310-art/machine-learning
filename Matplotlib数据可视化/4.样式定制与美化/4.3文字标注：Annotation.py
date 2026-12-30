'''
ax.annotate()
xy:被标注点的坐标(x,y)
xytext:文字放置的坐标
arrowprops:箭头的样式字典
'''

import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(0,10,50)
y = np.sin(x)
plt.style.use('ggplot')#这行代码一定要放在创建画布和绘图之前
fig,ax = plt.subplots(figsize=(6,4))
ax.plot(x,y,color='blue')
ax.set_title("Style:ggplot")
ax.annotate('Peak Value',
              xy=(np.pi/2,1),
              xytext=(np.pi/2+1,0.8),
              arrowprops=dict(facecolor='green',shrink=0.01))
plt.show()
