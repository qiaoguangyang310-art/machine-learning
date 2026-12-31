import matplotlib.pyplot as plt
import numpy as np
plt.style.use('seaborn-v0_8-whitegrid')

x = np.linspace(0,10,100)
y = np.sin(x)

fig,ax = plt.subplots(figsize=(6,4))
ax.plot(x,y,linewidth=2,color='royalblue',label='Signal')
ax.set_title("Final Output Example",fontsize=14)
ax.set_xlabel("Time(s)",fontsize=12)
ax.set_ylabel("Amplitude(V)",fontsize=12)
ax.legend()

#存为矢量图，插入Latex和论文都合适，推荐pdf
fig.savefig('figure_final.pdf',bbox_inches='tight')
#高清位图，ppt显示
fig.savefig('figure_final.png',dpi=300,bbox_inches='tight')
plt.tight_layout()
plt.show()