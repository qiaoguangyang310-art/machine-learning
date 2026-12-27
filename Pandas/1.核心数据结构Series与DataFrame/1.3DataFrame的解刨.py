'''
拿到一个DataFrame要学会查看它的各个属性(Attributes)
'''
import numpy as np
import pandas as pd
#创建一个学生成绩表
data = {
    '姓名':['张三','李四','王五'],
    '语文':[90, 80, 85],
    '数学':[87, 82, 92],
    '英语':[74, 76, 86]
}
#转换成DataFrame
df = pd.DataFrame(data)
#设置行索引学号
df.index = ('S001','S002','S003')

print(df.shape)
print(df.columns)
print(df.index)
print(df.dtypes)

'''
把DataFrame的某一列取出来的时候,他就退化成了一个Series
'''
math_column = df['数学']
print(math_column)
print(type(math_column))