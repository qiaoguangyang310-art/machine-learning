'''
Figure:画布。最顶层的容器
Axes:具体的图标区域,几乎所有的操纵都是在Axes上进行的
养成plt.subplots()的习惯
'''

import matplotlib.pyplot as plt
import numpy as np

fig,ax = plt.subplots(figsize=(6,4))
#接下来的操作都是对ax发号指令
x = np.linspace(0,10,100)#0到10之间产生100个点
y = np.sin(x)

#在ax上画线
ax.plot(x,y,label="Sine Wave",color="blue")

#设置ax的标题
ax.set_title("My First Matplotlib Plot")

#设置横纵坐标轴的名称
ax.set_xlabel("Time(s)")
ax.set_ylabel("Amplitude")

#设置图表的边框
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

#加上网格线
ax.grid(True,linestyle="--",alpha =0.5)

#让label显示出来,相当于图例
ax.legend()

plt.savefig("sine_wave.png", dpi=300, bbox_inches="tight")
plt.show()
