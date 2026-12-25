# 操作步骤和注意事项以及解释

## 启动

确保终端当前位于 Notebook 所在文件夹，然后输入：
jupyter notebook

## 打开 Notebook

在 Jupyter 页面中找到：
jupyter-notebook-tutorial.ipynb
点击文件名，就能进入课程 Notebook

## 运行代码

点击第一个代码块，然后按Shift + Enter
这个快捷键的意思是：

- 运行当前单元格；
- 自动跳到下一个单元格。

## 导入单元格

import numpy as np
import matplotlib.pyplot as plt

## Python Numpy Tutorial代码

python没有x++和x--这种写法
x += 1
x -= 1
`True` 和 `False` 是布尔类型，首字母必须大写
`!=`：不等，这里相当于异或效果
它的规则是：**两个值不一样，结果为 True；两个值一样，结果为 False。**、

True != False  # True
True != True   # False
False != True  # True
False != False # False

Python 用英文单词，不用 `&&`、`||`、`!`

单引号和双引号都可以，效果一样

旧式字符串格式化

```python
hw12 = '%s %s %d' % (hello, world, 12)
print(hw12)        # hello world 12
```

- `%s`：放置字符串
- `%d`：放置整数

更现代的写法是
hw12 = f'{hello} {world} {12}'

capitalize()首字母大写，其余小写
upper()全部转成大写

### rjust(7)

右对齐，总长度为 7，左边补空格
print(s.rjust(7))  # "  hello"

### `center(7)`

居中，总长度为 7，两边补空格：

### `replace()`

替换所有指定内容

```python
print(s.replace('l', '(ell)'))
# "he(ell)(ell)o"
```

列表里`-1` 表示最后一个元素，`-2` 表示倒数第二个

### 删除并返回最后一个元素

```python
x = xs.pop()
print(x, xs)
# bar [3, 1, 'foo']
```

### 列表切片 Slicing

列表[起点:终点]
规则：**包含起点，不包含终点**
`print(nums[2:4])  # [2, 3]`

### 用 `enumerate()` 同时取得 索引和元素

```python
animals = ['cat', 'dog', 'monkey']

for idx, animal in enumerate(animals):
    print('#%d: %s' % (idx + 1, animal))
```

### 字典

print('cat' in d)  # True
判断字典里有没有 `'cat'` 这个键

#### `get()` 是字典的方法，意思是**安全地取值**。

字典.get(键, 默认值)

- 键存在：返回对应的值
- 键不存在：返回默认值，不会报错

## Numpy

NumPy 是 Python 科学计算的核心库。

- 高性能多维数组
- 对数组进行快速运算的工具

- `rank`：数组的维数
- `shape`：每一个维度的长度，用元组表示

b = np.array([[1, 2, 3],
              [4, 5, 6]])

b.shape  # (2, 3)
b.ndim   # 2,看的是有几个维度。

所以 NumPy 数组可以修改。

### 访问二维元素

```python
print(b[0, 0], b[0, 1], b[1, 0])
# 1 2 4
```

### 全零数组

a = np.zeros((2, 2))
print(a)
创建一个 `2 × 2`、全部是 `0` 的数组：
[[0. 0.]
 [0. 0.]]

### 全一数组

b = np.ones((1, 2))
print(b)

### 全为指定值的数组

c = np.full((2, 2), 7)
print(c)

创建一个 `2 × 2`、全部是 `7` 的数组

#### `np.full()` 的格式

`np.full((行数, 列数), 填充值)`

### 单位矩阵

d = np.eye(2)
print(d)

- 主对角线为 `1`
- 其他位置为 `0`

### 随机数组

e = np.random.random((2, 2))
print(e)

因为 `np.random.random()` 这个函数的规定就是：

> 因为 `np.random.random()` 这个函数的规定就是
> 生成 `[0.0, 1.0)` 范围内的随机浮点数。

- 可以等于 `0`
- 不能等于 `1`
- 通常是 `0.xxxx` 这样的小数

## NumPy 数组切片

如果想得到独立副本，可以用：
b = a[:2, 1:3].copy()
这样修改 `b` 就不会影响 `a`

import numpy as np

a = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])

列索引：  0  1  2  3
第0行：   1  2  3  4
第1行：   5  6  7  8
第2行：   9 10 11 12

b = a[:2, 1:3]  a[行切片, 列切片]

### 行部分 `[:2]`

取索引 `0、1`，也就是前两行。

### 列部分 `[1:3]`

取索引 `1、2`，也就是第 2、3 列

[[2, 3],
 [6, 7]]

切片是视图，不是复制
b[0, 0] = 77
这里修改的是 `b` 的左上角元素。

但因为 NumPy 的切片是原数组的**视图**，`b[0, 0]` 和 `a[0, 1]` 指向同一块数据，所以：print(a[0, 1])  # 77

### 整数索引和切片混用会降低维度

### 整数数组索引

a = np.array([[1, 2],
              [3, 4],
              [5, 6]])

print(a[[0, 1, 2], [0, 1, 0]])

行索引：[0, 1, 2]
列索引：[0, 1, 0]

它们一一配对，取
a[0, 0] = 1
a[1, 1] = 4
a[2, 0] = 5
所以结果是:[1 4 5]
形状是:(3,),也就是一维数组。

### 用整数数组索引，从每一行选一个元素

a = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9],
              [10, 11, 12]])

b = np.array([0, 2, 0, 1])

`b` 是每一行要选择的列索引

第 0 行选第 0 列
第 1 行选第 2 列
第 2 行选第 0 列
第 3 行选第 1 列

print(a[np.arange(4), b])

`np.arange(4)` 生成:[0, 1, 2, 3]

a[0, 0] = 1
a[1, 2] = 6
a[2, 0] = 7
a[3, 1] = 11


### 布尔数组索引

a = np.array([[1, 2],
              [3, 4],
              [5, 6]])

bool_idx = (a > 2)

`a > 2` 会逐个比较，得到一个和 `a` 形状相同的布尔数组

[[False, False],
 [True,  True],
 [True,  True]]

### NumPy 数据类型

### *是对应位置相乘

### 矩阵乘法要用 `dot()`

v = np.array([9, 10])
w = np.array([11, 12])
print(v.dot(w))
print(np.dot(v, w))

9 × 11 + 10 × 12 = 99 + 120 = 219

### 矩阵乘向量

就是用矩阵的**每一行**分别和向量相乘再相加

x = [[1, 2],
     [3, 4]]
v = [9, 10]

第一行
1 × 9 + 2 × 10
= 9 + 20
= 29

第二行
3 × 9 + 4 × 10
= 27 + 40
= 67

[29, 67]

## **读取 MATLAB 文件** 和 **计算点之间的距离**

- `loadmat()`：读取 `.mat` 文件
- `savemat()`：保存成 `.mat` 文件

### 导入距离计算函数

`from scipy.spatial.distance import pdist, squareform`

### pdist(x, 'euclidean')

计算所有点两两之间的欧氏距离，但只返回不重复的距离

### squareform()把这些距离整理成一个方阵

`scipy.spatial.distance.cdist`
`pdist` 计算**同一组点内部**两两之间的距离；`cdist` 计算**两组点之间**所有点对的距离

## 用 **matplotlib 画二维折线图**

```python
import numpy as np
import matplotlib.pyplot as plt
```

- `np`：用来生成数值
- `plt`：用来画图

`x = np.arange(0, 3 * np.pi, 0.1)`:生成从 `0` 到 `3π`、步长为 `0.1` 的一组横坐标

`y = np.sin(x)`:对每个 `x` 求正弦值，得到纵坐标

`plt.plot(x, y)`:根据 `x` 和 `y` 画出正弦曲线

`plt.show()`:显示图像。没有这一句，有些环境里图可能不会弹出来


## 同一张图里画正弦和余弦两条曲线

```python
x = np.arange(0, 3 * np.pi, 0.1)
y_sin = np.sin(x)
y_cos = np.cos(x)
```

- `x`：横坐标，从 `0` 到 `3π`，间隔 `0.1`
- `y_sin`：每个 `x` 对应的正弦值
- `y_cos`：每个 `x` 对应的余弦值

```python
plt.plot(x, y_sin)
plt.plot(x, y_cos)
```

连续调用两次 `plt.plot()`，就会把两条线画在同一张图里

```python
plt.xlabel('x axis label')
plt.ylabel('y axis label')
plt.title('Sine and Cosine')

```

分别设置：

- 横轴名称
- 纵轴名称
- 图的标题

`plt.legend(['Sine', 'Cosine'])`添加图例

```python
plt.plot(x, y_sin)  # 第一个
plt.plot(x, y_cos)  # 第二个

plt.legend(['Sine', 'Cosine'])
#`legend()` 里的顺序要和 `plot()` 的顺序对应
```

`plt.show()`显示图像

## 用 `subplot()` 把一张图分成多个小图

`plt.subplot(行数, 列数, 第几个)` 用来指定当前在哪一个小图里画图。

## **读取图片、修改颜色，并用 `imshow()` 显示**

`from scipy.misc import imread, imresize`:`imread()` 用来读取图片，`imresize()` 用来缩放图片

`img = imread('assets/cat.jpg')`:把猫的图片读成一个 NumPy 数组。图片里每个像素通常包含三个颜色通道

`img_tinted = img * [1, 0.95, 0.9]`:分别调整三个颜色通道
所以绿色和蓝色会稍微变暗，图片会偏暖一点。

```python
plt.subplot(1, 2, 1)
plt.imshow(img)
```

在左边显示原图

```python
plt.subplot(1, 2, 2)
plt.imshow(np.uint8(img_tinted))
```

在右边显示调色后的图
因为图片像素通常是 `0～255` 的整数，类型是 `uint8`。乘法后可能变成浮点数，`imshow()` 直接显示时可能出现异常，所以要转回 `uint8`