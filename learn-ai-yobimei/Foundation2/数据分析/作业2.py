import numpy as np
import matplotlib.pyplot as plt

# 解决中文显示问题
plt.rcParams["font.sans-serif"] = ["SimHei", "Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False

# Logistic 函数
def logistic(x, L=1, k=1, x0=0):
    return L / (1 + np.exp(-k * (x - x0)))

# 生成 x 的取值
x = np.linspace(-10, 10, 500)

# 1. 标准 Logistic 曲线
plt.figure(figsize=(8, 5))
y = logistic(x, L=1, k=1, x0=0)

plt.plot(x, y, label=r"$L=1,\ k=1,\ x_0=0$", linewidth=2)
plt.axhline(0.5, color="gray", linestyle="--", alpha=0.7)
plt.axvline(0, color="gray", linestyle="--", alpha=0.7)

plt.title("标准 Logistic 函数")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid(alpha=0.3)
plt.show()

# 2. 分别改变 L、k、x0
fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

# 改变 L
for L in [1, 2, 3]:
    axes[0].plot(x, logistic(x, L=L), label=f"L={L}")
axes[0].set_title("改变饱和值 L")
axes[0].set_xlabel("x")
axes[0].set_ylabel("f(x)")
axes[0].legend()
axes[0].grid(alpha=0.3)

# 改变 k
for k in [0.5, 1, 3]:
    axes[1].plot(x, logistic(x, k=k), label=f"k={k}")
axes[1].set_title("改变陡峭程度 k")
axes[1].set_xlabel("x")
axes[1].legend()
axes[1].grid(alpha=0.3)

# 改变 x0
for x0 in [-3, 0, 3]:
    axes[2].plot(x, logistic(x, x0=x0), label=f"x0={x0}")
axes[2].set_title("改变中点位置 x0")
axes[2].set_xlabel("x")
axes[2].legend()
axes[2].grid(alpha=0.3)

plt.tight_layout()
plt.show()
