import matplotlib.pyplot as plt 
import numpy as np
'''
定义布局结构
'A','A':表示第一行全是图A
'B','C':表示第二行左边是B,右边是C
'''
layout_design = [
    ['A','A'],
    ['B','C']
]

#创建画布
fig,ax = plt.subplot_mosaic(layout_design,figsize=(10,6))
x = np.linspace(0,10,100)
#操作大图A,B,C
ax['A'].plot(x,np.sin(x),color='red')
ax['B'].scatter(x,np.random.normal(0,1,100),color='blue')
ax['C'].hist(np.random.normal(0,1,1000),color='green')

plt.tight_layout()
plt.show()