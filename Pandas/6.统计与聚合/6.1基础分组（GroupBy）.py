'''
df.groupby('分组列名')['计算列名'].统计函数()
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
#按照部门统计总体的销售额
dept_sales = df.groupby('部门')['销售额'].sum()
print(dept_sales.reset_index())
print(dept_sales)