import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0,10,50)

#创建一个2行2列的画布
#sharex=True 所有子图共享x轴
#sharey=True 所有子图共享y轴
#本质是共享量程
fig,axs = plt.subplots(2,2,figsize=(8,6),sharex=True,sharey=True)
axs[0,0].plot(x,np.sin(x),color='red')
axs[0,1].plot(x,np.cos(x),color='blue')
axs[1,0].scatter(x,np.sin(x)*np.cos(x),color='green')
axs[1,1].plot(x,-np.sin(x),color='purple',linestyle='--')
plt.tight_layout()
plt.show()