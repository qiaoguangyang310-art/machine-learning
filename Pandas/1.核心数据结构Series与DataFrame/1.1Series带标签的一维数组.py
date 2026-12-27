'''
Series一维数组相当于excel的一列,引入了索引/列名的概念
'''
import pandas as pd
import numpy as np

s1 = pd.Series([10,20,30,40])
print("默认索引的Series")
print(s1)

#给每一行数据起名字
s2 = pd.Series([5.5,3.0,15.0],index=['苹果','香蕉','榴莲'])
print("\n自定义索引的Series")
print(s2)

#可以像查字典一样查询数据
print(f"\n榴莲的价格：{s2['榴莲']}")