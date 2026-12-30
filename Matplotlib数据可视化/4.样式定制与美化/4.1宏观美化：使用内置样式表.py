'''
查看所有可用风格:print(plt.style.available)
使用风格(plt.style.use('风格名'))
'''
import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(0,10,50)
y = np.sin(x)
plt.style.use('ggplot')#这行代码一定要放在创建画布和绘图之前
fig,ax = plt.subplots(figsize=(6,4))
ax.plot(x,y,color='blue')
ax.set_title("Style:ggplot")
plt.show()