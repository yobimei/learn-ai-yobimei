import numpy as np
data_matrix=np.arange(100).reshape(10,10)
print("原始矩阵：")
print(data_matrix)
#子矩阵
center_matrix = data_matrix[3:7, 3:7]
print("\n中心 4*4 子矩阵：")
print(center_matrix)
#布尔索引
data_matrix[data_matrix > 75] = 0
print("\n大于 75 的元素变为 0 后：")
print(data_matrix)
#在乘0.8前先备份
backup = data_matrix.copy()
data_matrix = data_matrix.astype(np.float64)
data_matrix *= 0.8
print("\n全部元素乘以 0.8 后：")
print(data_matrix)
#最大值
max_value = np.max(data_matrix)
print(max_value)
#`argmax()`：找到最大值在展开后的一维数组中的位置
place_index = np.argmax(data_matrix)
print(place_index)
row, col = np.unravel_index(place_index, (10,10))
print("\n最大值:", max_value)
print("行索引：", row)
print("列索引：", col)
