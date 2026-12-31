import matplotlib.pyplot as plt
import numpy as np
x = np.linspace(0,20,50)
fig,axs = plt.subplots(3,3,figsize=(9,9))
#eumerate每次返回序号+对象
for i,ax in enumerate(axs.flatten()):
    ax.plot(x,np.sin(x+i))
    ax.set_title(f"Plot{i+1}")
    ax.grid(True)
plt.tight_layout()
plt.show()
