'''
对一列求总和和平均值：grouped.agg(['sum','mean'])
对多列进行操作：grouped.agg({'列A':'sum','列B':'mean'})
'''
import numpy as np
import pandas as pd
data = {
    '部门':['销售一部','销售一部','销售二部','销售二部','销售一部'],
    '销售员':['张三','李四','王五','赵六','张三'],
    '年份':[2023,2023,2023,2023,2024],
    '销售额':[10000,12000,9000,8000,15000]
}
df = pd.DataFrame(data)
print(df)
stats = df.groupby('部门')['销售额'].agg(['max','min','mean'])
print(stats.reset_index())
print(stats)