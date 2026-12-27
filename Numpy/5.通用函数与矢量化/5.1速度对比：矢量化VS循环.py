import numpy as np
import time as t
#将100万个数字求和
data = np.random.rand(1000000)

#python原生循环
start = t.time()
sum = 0
for i in data:
    sum+=i
end = t.time()
print(f"{end-start}")


#numpy矢量化操作
start = t.time()
sum = np.sum(data)
end = t.time()
print(f"{end-start}")

