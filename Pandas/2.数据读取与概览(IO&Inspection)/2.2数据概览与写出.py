'''
a.head()/tail()默认看前五行和后五行
b.shape查看行和列
c.info()每一列的数据类型以及是否有缺失值
d.describe()快速统计每一列的均值、标准差、最大最小值、三分位数
'''
import pandas as pd
import io

csv_content = """
ID,姓名,年龄,成绩,班级
S001,张三,20,90,A班
S002,李四,21,88,A班
S003,王五,,76,B班
S004,赵六,20,92,B班
S005,钱七,20,59,A班
"""

df = pd.read_csv(io.StringIO(csv_content))
print(df)
print(df.head(3))
print(df.shape)
print(df.info())
print(df.describe())

#数据写出
df.to_csv('result.csv',index=False,encoding='utf-8')
df.to_excel('result.xlsx',index=False)
