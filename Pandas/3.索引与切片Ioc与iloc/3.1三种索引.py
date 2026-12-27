'''
df['列名']只能取列不能取行,而loc和iloc允许[行，列]的二维方式精准切割数据
loc标签索引:只认标签,不管第几行。df.loc[行标签，列标签]（！！！包含结束点）
iloc位置索引:只认下标,不认名字。df.iloc[行位置，列位置]（不包含结束点）
布尔索引：筛选出满足条件的行
'''
import numpy as np
import pandas as pd
data = {
    '姓名':['张三','李四','王五','赵六'],
    '年龄':[20,21,22,20],
    '成绩':[95,88,75,92]
}
df = pd.DataFrame(data,index=['S001','S002','S003','S004'])
print(df)

#loc看名字
print(df.loc['S001','姓名'])
#查询S001到S003的所有人，且只要姓名和成绩
print(df.loc['S001':'S003',['姓名','成绩']])

#iloc看位置
print(df.iloc[0,0])
print(df.iloc[0:2,0:3])

#筛选出成绩大于90的人
mask = df['成绩']>90
filtered_df = df[mask]
print(filtered_df['姓名'])

#把S001的成绩改为100
df.loc['S001','成绩'] = 100
print(df)