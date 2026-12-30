'''
使用seaborn-v0_8-whitegrid风格（简洁，适合论文）
同时绘制实验数据和拟合曲线
标注出数据的异常值
自定义图例和轴标签
'''
import matplotlib.pyplot as plt
import numpy as np
plt.style.use('seaborn-v0_8-whitegrid')
x = np.linspace(0,10,20)
y_theoretical = 0.5 * x **2
y_experiment = y_theoretical + np.random.normal(0,3,20)

#制造一个异常值
y_experiment[15] = 10
outlier_x = x[15]
outlier_y = y_experiment[15]

fig,ax = plt.subplots(figsize=(8,5))
#理论曲线
ax.plot(x,y_theoretical,color='red',linestyle='--',linewidth=2,
        label='Theoretical')
#实验曲线
ax.scatter(x,y_experiment,color='blue',s=60,alpha=0.7,edgecolors='white',
        label='Experimental')#s等于60：散点尺寸

ax.annotate('Outlier (Error)',
            xy=(outlier_x,outlier_y),
            xytext=(outlier_x-3,outlier_y+10),
            arrowprops = dict(facecolor='black',shrink=0.01),
            fontsize = 12,color = 'darkred'
            )
ax.set_title("Experiment Result Analysis",fontsize=16,fontweight='bold')
ax.set_xlabel("Time(s)",fontsize=12)
ax.set_ylabel("Velocity(m/s)",fontsize=12)
ax.legend()
ax.grid(True,linestyle=':',alpha=0.6)

plt.tight_layout()
plt.savefig('result.png',dpi=1000,bbox_inches='tight')
plt.show()

