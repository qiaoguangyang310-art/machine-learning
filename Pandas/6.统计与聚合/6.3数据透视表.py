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
print("---------------------------------")
pivot_table = pd.pivot_table(df,
                             index = '销售员',
                             columns = '年份',
                             values= '销售额',
                             aggfunc = 'sum',
                             fill_value = 0)
print(pivot_table)