'''
DataFrame二维表格,本质上是由多个numpy拼接而成的字典,它们共享同一个索引(index).
三要素 index,column,value分别是行索引,列索引,数据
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
print(df)