'''
(0,1)之间均匀采样,np.random().rand(d0,d1,d2...)
标准正态分布,np.randdom().randn(d0,d1...)
随机整数,np.random.randint(low,high,size)
'''
import numpy as np
uniform_data = np.random.rand(2,3)
print(uniform_data)

normal_data = np.random.randn(2,3)
print(normal_data)

dice = np.random.randint(1,7,10)
print(dice)

#随机抽样(choice)
items = ['苹果','香蕉','橘子']
pick = np.random.choice(items,size=2,replace=False)#replace=flase 表示不放回抽样
print(pick)