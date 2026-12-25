import numpy as np

np.random.seed(0)

points_A = np.random.randint(0, 101, size=(5, 2))
points_B = np.random.randint(0, 101, size=(8, 2))
print("points_A为:")
print(points_A)

print("\npoints_B为:")
print(points_B)


diff = points_A[:, np.newaxis, :] - points_B[np.newaxis, :, :]
distance_matrix = np.sqrt(np.sum(diff ** 2, axis=2))
print("\n距离矩阵:")
print(distance_matrix)
print("距离矩阵形状：", distance_matrix.shape)


min_distance = np.min(distance_matrix, axis=1)
print("验证结果应为一个长度为 5 的一维数组:")
print(min_distance.shape)
print("\n每个 A 点的最小距离为：")
print(min_distance)

mask = distance_matrix < 20
valid_B = np.any(mask, axis=0)
indices = np.where(valid_B)[0]

print("\n符合条件的 B 点索引：")
print(indices)