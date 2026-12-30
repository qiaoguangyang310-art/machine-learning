'''
df.isnull():返回一个巨大的布尔表(哪里是空那里就是True)
df.isnull().sum():告诉你每一列有多少个空值
处理策略
a.处理空值
删除
df.dropna():只要这一行有一个空值，整行删除
df.dropna(how='all'):只有当这一行全部都是空值时才删除
填充
df.fillna(0):全部填写0
df['Age'].fillna(df['Age'].mean()):高阶操作，用平均值填补空白
'''
'''
b.处理重复值
查找:df.duplicated()
删除:df.drop_duolicates
参数:keep='first'(保留第一个)
keep='last'(保留最后一个)
'''
'''
c.数据类型转换
查看类型:df.dtypes
强制转换:df['列名'].astype('类型名')
df['Price'].astype('int')
df['Data'].astype('datatime64')
'''

import pandas as pd
import numpy as np
#1.创建一个脏数据表
raw_data = {
    '姓名':['张三','李四','王五','张三','赵六'],
    '年龄':[25,np.nan,30,25,'22'],
    '收入':[5000,6000,np.nan,5000,4500]
}
df = pd.DataFrame(raw_data)
print(df)

print(df.dtypes)
print("---去除重复行---")
df = df.drop_duplicates()
print(df)

print("\n---检查缺失值数量---")
print(df.isnull().sum)

print("---填充缺失值---")
#先把年龄转化为float
df['年龄'] = df['年龄'].astype(float)
mean_age = df['年龄'].mean()
df['年龄'] = df['年龄'].fillna(mean_age)
df['收入'] = df['收入'].fillna(0)
print(df)