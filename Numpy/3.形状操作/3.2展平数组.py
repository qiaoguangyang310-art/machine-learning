'''reshape的逆操作,
ravel()返回视图，速度快，
flatten（）返回副本速度慢
'''
import numpy as np
arr = np.array([[1,2],[3,4]])

#flatten(副本)
flat_copy = arr.flatten()
flat_copy[0] = 100
print(f"原始数组:\n{arr}")
print(f"flatten返回副本:\n{flat_copy}")

#ravel(视图)
vavel_view = arr.ravel()
vavel_view[0] = 100
print(f"原始数组:\n{arr}")
print(f"ravel返回视图:\n{vavel_view}")

