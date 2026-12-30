'''
apply既能用于Series，又能用于DataFrame
可以把自己写的Python函数丢给他，会把这一列的每一个数据都计算一遍
Series.apply():对这一列的每一个元素执行函数
DataFrame.apply():通常配合axis=1,对每一行执行函数（可以同时用到多行数据）
'''
'''
lambda 输入变量：输出结果
'''

import pandas as pd
data = {
    '商品':['Apple','Banana','Cherry','Durian'],
    '单价':[10,5,20,50],
    '产地代码':['US','CN','US','TH']
}

df = pd.DataFrame(data)

#商品名称转化成大写并且加上’Fresh‘前缀
#方法A：定义函数
def format_name(name):
    return "Fresh " + name.upper()
df['商品展示名'] = df['商品'].apply(format_name)
print(df)

#方法B:lambda表达式
df['商品展示名'] = df['商品'].apply(lambda x:"Fresh "+x.upper())

#演示DataFrame.apply()
def calc_tax_price(row):
    price = row['单价']
    code = row['产地代码']

    if code=='US':
        return price*1.10
    else:
        return price*1.05

df['税后价'] = df.apply(calc_tax_price,axis=1)
print(df)

