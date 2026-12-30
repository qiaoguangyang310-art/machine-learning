'''
map仅用于一列数据，传入一个字典{旧值：新值}
找不到会变成NaN
'''
import pandas as pd
data = {
    '商品':['Apple','Banana','Cherry','Durian'],
    '单价':[10,5,20,50],
    '产地代码':['US','CN','US','TH']
}

df = pd.DataFrame(data)
print(df)
print("---产地代码转换成中文---")
country_map = {
    'US':'美国',
    'CN':'中国',
    'TH':'泰国'
}
df['产地'] = df['产地代码'].map(country_map)
print(df)