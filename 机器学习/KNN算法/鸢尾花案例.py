'''
案例：通过KNN算法实现鸢尾花的分类操作

回顾：机器学习项目的研发过程
    1.加载数据
    2.数据预处理
    3.特征工程
    4.模型训练
    5.模型评估
    6.模型预测
'''

#导包
from sklearn.datasets import load_iris                            #加载鸢尾花数据集
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score
from sklearn.preprocessing import StandardScaler
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

#1.定义函数，加载鸢尾花数据集，并查看数据集
def dm01_loadiris():
    #1.加载鸢尾花数据集.
    iris_data = load_iris()
    #2.查看数据集信息
    # print(f"数据集：{iris_data}")
    # print(f"数据集的类型：{type(iris_data)}")
    #3.查看数据集所有的键
    print(f"数据集所有的键：{iris_data.keys()}")
    #4.查看数据集的键对应的值
    print(f"数据集的键对应的值：\n{iris_data.data[:5]}") 
    print(f'具体的标签：{iris_data.target[:5]}')
    print(f'特征名称：{iris_data.target_names}')
    print(f'特征名称：{iris_data.feature_names}')
    # print(f'数据集的描述信息：{iris_data.DESCR}')
    print(f'数据集的框架：{iris_data.frame}')
    print(f'数据集的文件名：{iris_data.filename}')
    print(f'数据集的数据模型：{iris_data.data_module}') #在哪一个包下

#2.定义函数，绘制数据集的散点图
def dm02_showiris():
    #1.加载数据集
    iris_data = load_iris()
    #2.把鸢尾花数据集封装成DataFrame对象
    iris_df = pd.DataFrame(iris_data.data,columns=iris_data.feature_names)
    #3.增加标签列
    iris_df['label'] = iris_data.target
    #print(iris_df)
    #4.通过Seaborn绘制散点图
    #参1：数据集 参2:x轴 参3：y轴   参4：分组依据  参5：是否绘制回归曲线
    sns.lmplot(data=iris_df,x='sepal length (cm)',y='sepal width (cm)',hue='label',fit_reg=True)
    #5.设置标题
    plt.title('iris data')
    plt.tight_layout()
    plt.show()

#3.定义函数，切分训练集和测试集合
def dm03_split_train_test():
    #1.加载数据集合
    iris_data = load_iris()
    #2.数据预处理：按照8：2或者7：3的比例切分数据集和测试集
    #参1：特征数据  参2：标签数据   参3：测试集的比例   参4：随机种子
    #random_state:随机种子，随机种子相同每次生成的随机数也相同
    x_train,x_test,y_train,y_test = train_test_split(iris_data.data,iris_data.target,test_size=0.2,random_state=23)

    #打印切割以后的结果
    print(f'训练集的特征:{x_train},个数:{len(x_train)}')
    print(f'训练集的标签:{y_train},个数:{len(y_train)}')
    print(f'测试集的特征:{x_test},个数:{len(x_test)}')
    print(f'测试集的标签:{y_test},个数:{len(y_test)}')

#4.定义函数，实现鸢尾花完整案例--加载数据--数据预处理--特征工程--模型训练--模型评估--模型预测
def dm04_iris_evaluate_test():
    #1.加载数据集
    iris_data = load_iris()
    #2.数据预处理，按照8：2的比例切分训练集和测试集
    x_train,x_test,y_train,y_test = train_test_split(iris_data.data,iris_data.target,test_size=0.2,random_state=88)
    #3.特征工程
    #特征提取：四列都是需要的。
    #特征预处理：原数据集四列数据差值不大，所以无需预处理，但是加入预处理会使得我们代码逻辑更加完善，所以加入。
    #3.1创建标准化对象
    transfer = StandardScaler()
    #3.2对特征列进行标准化，即：x_train和x_test
    #fit_transform:兼具fit和transform功能，即训练和转换，该函数适用于第一次进行标准化的时候使用，一般用于处理训练集
    x_train = transfer.fit_transform(x_train)
    #transform：只有转换，该函数适用于：重复进行标准化动作时使用，一般用于对测试集进行标准化
    x_test = transfer.transform(x_test)

    #4.模型训练
    #4.1创建模型对象
    estimator = KNeighborsClassifier(n_neighbors=3)
    #4.2具体的训练模型的动作
    estimator.fit(x_train,y_train)

    #5.模型预测
    #5.1对刚才切分的测试集进行测试
    y_pred = estimator.predict(x_test)
    print(f'预测结果是：{y_pred}')
    #5.2对新的数据集进行测试
    #自定义测试数据集合
    my_data = [
        [7.8,2.1,3.9,1.6]
    ]
    #新数据集合也要标准化
    my_data = transfer.transform(my_data)
    y_pred_new = estimator.predict(my_data)
    print(f"预测值是：{y_pred_new}")

    #查看上述数据集，每种分类的预测概率
    y_pre_proba = estimator.predict_proba(my_data)
    print(f"各分类概率是：{y_pre_proba}")

#5.模型评估
    #方式1：直接评分：基于训练集的特征和标签
    print(f'正确率（准确率）：{estimator.score(x_test,y_test)}')
    #方式2：基于测试集的标签和预测结果进行评分
    print(f'正确率（准确率）：{accuracy_score(y_test,y_pred)}')


#5.测试
if __name__ == '__main__':
    # dm01_loadiris()
    # dm02_showiris()
    # dm03_split_train_test()
    dm04_iris_evaluate_test()



