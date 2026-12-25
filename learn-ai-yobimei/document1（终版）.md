# 文档1

## 数据容器

```python
name_list=["a","b","c"] #在这个代码里定义了新的数据结构，这就是数据容器，一个容器可以容纳多份数据
```

> 学习数据容器就是为了批量存储或批量使用多份数据

- 数据容器：
一种可以容纳多份数据的数据类型，容纳的每一份数据称之为一个元素，每一个元素可以是任意类型的数据，如字符串，数字，布尔等等
- 数据类型根据特点的不同，如是否支持重复元素，是否可以修改，是否有序等，分为五类，分别是:列表(list),元组(tuple),元符串(str),集合(set),字典(dic)，它们都各有特点，但都满足可以容纳多个元素的特点

## 基础容器1：列表

### 定义列表

- **字面量**
[元素1，元素2，元素3,......]
- **定义变量**

```python
变量名称=[元素1，元素2，元素3，......]
```

- **定义空列表**

```python
变量名称=[] #方式一
变量名称=list() #方式二
```

> 列表内的每一个数据称之为元素
>
> 以[]作为标识
> 列表内每一个元素之间，用逗号隔开

#### 例子1

```python
name_list=["a","b","c"]
print(name_list) #结果：['a','b','c']
print(type(name_list)#结果：<class'list'>
```

> 列表可以一次存储多个数据，且可以为不同的数据类型，支持嵌套
> 在列表里面再存入列表，这种行为我们把它叫做嵌套

- **嵌套列表的定义**

```python
my_list=[[1,2,3],[4,5,6]]
print(my_list)
print(type(my_list)) #结果：<class'list'>
```

### 列表的下标索引

- 使用列表的下标索引从列表中取出特定的元素
- 在列表中可以储存多个元素，元素是有顺序的
- 列表中的每一个元素都有其位置下标索引，从前往后的方向，从0开始一次递增
- 我们只需要按照下标索引，即可取得对应的元素

```python
name_list=["Tom","Lily","Rose"]
print(name_list[0])#结果：Tom
print(name_list[1])#结果：Lily
```

> 注意：这里'Tom','Lily','Rose'用单引号，双引号都可以，这两种写法完全等价

```python
#单引号
name_list=['Tom','Lily','Rose']
#s双引号
name_list=["Tom","Lily","Rose"]
```

- 或者可以反向索引，也就是从后往前，从-1开始，依次递减(-1,-2,-3)

```python
name_list=["Tom","Lily","Rose"]
print(name_list[-1])#结果是Rose
print(name_list[-2])#结果是Lily
print(name_list[-3])#结果是Rose
```

#### **嵌套列表的下标索引**

- 如果列表是嵌套的列表，同样支持下标索引

！[嵌套列表图]((./img/嵌套.png))

- 如果想取出来一个元素，如何用下标索引取它：
写两层下标索引就可以了

```python
列表[1][0]
```

> 总结
>
> 列表的下标索引是：列表的每一个元素，都有编号，称之为下标索引,**从前往后**方向，编号从0开始递增，**从后往前**方向，编号从-1开始递减
> 要注意下标索引的取值范围，超出范围无法取出元素，并且会报错

### 列表的常用操作（方法）和特点

- 定义
- 使用下标索引获取值
- 插入元素
- 删除元素
- 清空列表
- 修改元素
- 统计元素个数

#### 函数和方法

回忆：函数是一个封装的代码单位，可以提供特定功能
在python中，如果把函数定义为class类的成员，那么函数会称之为方法

```python
#函数
def add(x,y)
return x+y
#方法
class student:
    def add(self,x,y): #self 是实例方法必须放的一个参数，代表对象本身
        return x+y
```

- 方法和函数功能一样，有传入参数，有返回值，只是方法的使用格式不同，调用方式不同
- 函数的使用：num=add(1,2),函数可以直接通过函数名来传入参数
- 方法的使用：

```python
student=student()
num=student.add(1,2)
```

#### 列表的查询功能

- 功能：查找指定元素在列表的下标，如果找不到，报错value error
- 语法：列表.index(元素)

> index就是列表对象（变量）内置的方法（函数）

```python
my_list=["a","b","python"]
#查找某元素在列表内对应的下标索引
index=my_list.index("a")
print(f"a在列表中的下标索引是：{index}") #结果：a在列表中的下标索引是：0
```

> 如果被查找的元素不存在，会报错：Value Error:"hello" is not in list

#### 修改指定下标索引的值

语法:列表[下标]=值
可以使用如上语法直接对指定下标（正向，反向下标均可）的值进行重新赋值(修改)

#### 在列表中进行元素的插入

语法：列表.insert(下标，元素)，在指定的下标元素位置插入指定的元素

```python
my_list=[1,2,3]
my_list.insert(1,"b")
print(my_list)#结果：[1,"b",2,3]
```

#### 在列表中进行元素的追加

追加元素：
我们将一个元素追加到列表的尾部
语法：列表.append(元素)，将指定元素追加到列表的尾部

```python
my_list=[1,2,3]
my_list.append(4)
print(my_list) #结果：[1,2,3,4]
```

追加元素方式二：
语法：列表extend（其它数据容器）将其它数据容器内容取出，依次追加到列表尾部

```python
my_list[1,2,3]
my_list.extend([4,5,6])
print(my_list) #结果：[1,2,3,4,5,6]
#在列表的尾部追加一批新元素
my_list2=[1,2,3]
my_list.extend(my_list2)
print(f"列表追加了一个新的列表hou,结果是：{mylist}")
```

> append追加单个元素，extend追加一批元素

#### 元素的删除

语法一：del 列表[下标]
语法二：列表.pop(下标)

演示：删除指定下标索引的元素（两种方式）

```python
my_list=["a","b","c"]
#方式1
del my_list[2]
print(f"列表删除的结果是：{my_list}") #结果是：['a','b']
#方式2
element=my_list.pop(2)
print(f"通过pop方法取出元素后列表内容为：{my_list},取出的元素是：{element}")
```

> pop方式不仅能把元素删掉，还能把删掉元素作为返回值去得到

#### 删除元素在列表中的第一个匹配项

语法：列表.remove(元素)

```python
my_list=[1,2,3,2,3]
my_list.remove(2)
print(my_list)#结果：[1,3,2,3]
```

#### 把整个列表清空

清空列表内容，语法：列表.clear()

```python
my_list=[1,2,3]
my_list.clear()
print(my_list) #结果：[]
```

#### 统计列表内某个元素的数量

语法：列表.count(元素)

```python
my_list=[1,1,1,2,3]
print(my_list.count(1)) #结果：3
```

#### 统计列表内有多少元素

语法：len(元素)
可以得到一个int数字，表示列表内的元素数量

```python
my_list=[1,2,3,4,5]
print(len(my_list))
```

### 列表特点

- 可以容纳多个元素（上限为2**63-1）
- 可以容纳不同类型的元素
- 数据是有序存储的（有下标序号）
- 允许重复数据存在
- 可以修改（诸如删除元素等）

### 列表的遍历循环

1. 掌握使用while循环，遍历列表的元素
2. 掌握使用for循环，遍历列表的元素

#### 定义

将容器内元素依次取出进行遍历的行为称之为元素的遍历

##### while循环Q&A

1. 如何在循环中取出列表的元素：使用列表[下标]的方式取出
2. 循环条件如何控制：定义一个变量表示下标，从0开始
3. 循环条件为：下标量<列表元素的数量

语法：

```python
index=0
while index<len(my_list):
    元素=my_list[index]
    对元素进行处理
    index+=1
```

示例：

```python
my_list=["小白"，"小红"，"小米"]
index = 0
while index <len(my_list)：
element=my_list[index]
print(f"列表的元素:{element}")
index+=1
```

#### for循环Q&A

除了while循环外，还有另外一种循环形式：for循环。对比while循环，for循环更加适合对列表等数据容器进行遍历
语法：

```python
for 临时变量 in 数据容器：
对临时变量进行处理
```

> 表示：从容器内依次取出元素并赋值到临时变量上，在每一次循环中我们可以对临时变量进行处理  
> Python 定义变量不用写类型，直接 `变量名 = 值` 就行

```python
def list_for_func():        #告诉 Python，我要创建一个函数
    my_list=[1,2,3,4,5]     #用中括号而不是花括号
    for element in my_list: # element 就是 for 自动生成的临时变量
        print(f"列表的元素有:{element}")

```

> 定义完不会自动执行，要调用才会运行--list_for_func()

#### while循环和for循环对比

都是循环语句,但细节不同:

> 循环控制上

- while循环可以自定义循环条件,并且自行控制
- for循环不可以自定循环条件,只可以一个个从容器内取出数据

> 在无限循环上

- while可以通过条件控制达到无限循环
- for循环适合干遍历数据容器的场景或简单的固定次数循环场景

##### 练习案例:取出列表里的偶数

要求:定义一个列表内容是[1,2,3,4,5,6,7,8,9,10],遍历列表取出列表内的偶数,并存入一个新的列表中,使用while循环和for循环各操作一次

```python
#while循环
my_list=[1,2,3,4,5,6,7,8,9,10]
even_while=[]
i=0
while i<len(my_list):
    num=my_list[i]
    if num%2==0:
        even_while.append(num)
    i+=1 #放到if外面
print(even_while)
```

```python
#for循环
even_for=[]
for num in my_list:
    if num%2==0:
        even_for.append(num)
print(even_for)
```

## 基础容器2：字典

### 定义字典

- Python 里一种**键值对（key-value）**形式的可变容器，用来存储一一对应的映射关系。
- 功能：通过key找到对应的value
- 同样使用{},不过存储的元素是一个个的键值对
- **定义字典字面量：**

```python
{key:value,key:value,...,key:value}
```

- **定义空字典：**

```python
my_dict={} #空字典定义方式1
my_dict=dict() #空字典定义方式2
```

> 注意事项
>
> 1. 键和值组合到一起称为键值对,组合到一起才称为一个元素
> 2. python中的key是不可以重复的，重复key会发生覆盖
> 3. 字典里的key和value可以是任意数据类型(key不可为字典)，只要key不为字典，那么剩下的其余类型key都可以充当，那么value没有任何限制了，value可以是字典，可以是列表，可以是元组，可以是字符串，可以是数字，那么就表明，字典是可以嵌套的

### 例题

![dict例题](./img/dict_example.png)

```python
{"姓名"：{"语文"：77,"数学":66，"英语"：33}}
```

> 对于像字典像列表这样的元素定义，这里面写回车是不会有任何影响的，它们元素之间的分割完全看逗号，回车符是不会影响定义的，还能让排版更美观

- 嵌套字典取值

```python
stu_score_dic=["熊大"]["语文"]
```

> 总结
>
> 1. 为什么使用字典：字典可以提供基于key检索value的场景实现
> 2. 字典内key不允许重复，重复添加等同于覆盖原来的数据
> 3. 字典不可以使用下标索引，而是通过key检索value

### 字典的常用操作

- 新增元素

```python
字典[key]=value #结果：字典被修改，增添了新元素
```

例题：
！[例题](./img/add_element.png)

- 更新元素

```python
字典[key]=value #字典被修改，元素被更新
```

- 删除元素

```python
字典.pop(key) #结果：获得key指定的value，同时字典被修改，同时指定key的数据被删除
```

```python
stu_score={
    "a":77,
    "b":88,
    "c":99
}
value=stu_score.pop("a")
print(value)#结果：77
print(stu_score)#结果：{ "b":88,"c":99}
```

```python
字典.clear()#结果：字典被修改，元素被清空
```

结果：{}

- 获取全部的key

```python
字典.key() #结果：得到字典中全部Key
```

```python
stu_score={
    "a"=77,
    "b"=88,
    "c"=99
}
keys=stu_score.key()
print(keys) #结果：dic_keys(['a','b','c'])
```

- 遍历字典

```python
#方式一
for key in keys：
    print(f"字典的key是：{key}")
    print(f"字典的value是：{my_dic[key]}")
#方式二：直接对字典进行for循环，每一次循环都是直接得到key
for key in my_dict:
    print(f"字典的key是:{key}")
    print(f"字典的value是:{my_dict[key]}")

```

> 字典不支持下标索引，故字典不可以使用while循环

- 统计字典内的元素数量，使用len()函数

```python
num=len(my_dict)
print(f"字典中元素的数量有:{num}个")
```

> 字典有如下特点
>
> 1. 可以容纳多个数据
> 2. 可以容纳不同类型的数据
> 3. 每一份数据是keyvalue键值对
> 4. 通过key获取value,key不可以重复
> 5. 不支持下标索引
> 6. 可以修改(增加删除更新元素等等)
> 7. 支持for循环，不支持value循环

## 函数

### lambda匿名函数

函数的定义中：

1. def关键字，可以定义带有名称的函数
2. lambda关键字，可以定义匿名的函数（无名称）

> 有名称的函数，可以基于其名称重复使用
> 无名称的函数，只可临时使用一次

匿名函数定义语法：

```python
lambda 传入参数：函数体（一行代码）
```

- lambda 是关键字，表示定义匿名函数
- 传入参数表示匿名函数的形式参数，如 ：x,y 表示接收两个形式参数
- 函数体，就是函数的执行逻辑，要注意：只能写一行代码，无法写多行代码

#### 示例

- 通过def关键字，定义一个函数并传入，如下图

```python
def test_func(compute):
    result=compute(1,2)
    print(result)
def compute(x,y):
    return x+y
test_func(compute)
```

- 通过lambda关键字，传入一个一次性使用的lambda匿名函数

```python
def test_func(compute):
    result=compute(1,2)
    print(result)
test_func(lambda x,y:x+y)
```

> lambda使函数非常简单
> 如果函数要写多行代码，不可用lambda函数，要使用def定义带名函数

### 装饰器

#### 定义装饰器

装饰器是一种特殊的函数，用于修改其他函数的行为，它们可以用来修改扩展或者增强原有功能，而无需修改原函数的代码

#### 装饰器优势

在不修改原始函数代码的情况下增加功能，提供了一种可扩展性和模块化的编程方式

#### 装饰器语法

```python
@decorator
def function():
    pass
```

```python
def decorator_name(function):
    def wrapper():
        #在这里添加功能增强的代码
        function()
        #可以在这里添加更多行为
    return wrapper
```

```python
#固定写法
def outer(func): #outer编写完后得有一个参数，这个参数写成什么都没所谓
    def x(): #函数名写成什么也没所谓
        #在执行原函数前触发
        print("准备开始")
        func() #内部函数传入参数，被装饰的原函数
        print("执行结束")
    
        #在执行原函数后触发
    return x
@ouer
def send_wechat():
    print("微信")

@outer
def send_email():
    print("邮件")

@outer
def send_sms():
    print("短信")
```

#### 装饰器原理

```python
@ouer  #send_wechat=outer(send_wechat)
def send_wechat():
    print("微信")
```

#### 装饰器参数

原函数本身是有参数的

```python
def send_wechat():
    print("微信"，body)
if __name__=='__main__':
    send_wechat("你好")
#结果:微信 你好
```

对上述这些东西编写装饰器

```python
def outer(func): #outer编写完后得有一个参数，这个参数写成什么都没所谓
    def x(a): #函数名写成什么也没所谓
        #在执行原函数前触发
        print("准备开始")
        func(a) #内部函数传入参数，被装饰的原函数
        print("执行结束")
        return x
@outer   
def send_wechat(body):
    print("微信"，body)

if __name__=='__main__':
    send_wechat("你好")
# 在x()和func()里面传入参数
```

传入动态参数

```python
def outer(func): #outer编写完后得有一个参数，这个参数写成什么都没所谓
    def x(*args,**kwargs): #函数名写成什么也没所谓
        #在执行原函数前触发
        print("准备开始")
        func(a) #内部函数传入参数，被装饰的原函数
        print("执行结束")
        return x
@outer   
def send_wechat(to,body):
    print("微信"，to,body)

if __name__=='__main__':
    send_wechat("pp","你好")
```

```python

def outer(func): #outer编写完后得有一个参数，这个参数写成什么都没所谓
    def x(*args,**kwargs): #函数名写成什么也没所谓
        #在执行原函数前触发
        print("准备开始")
        func(*args,**kwargs) #内部函数传入参数，被装饰的原函数
        print("执行结束")
        return x
@outer        
def send_wechat(body):
    print("微信,body")

@outer
def send_email(to,body):
    print("邮件",to,body)

@outer
def send_sms(to,body,info):
    print("短信",,to,body,info)

if __name__=='__main__':
    send_wechat("pp","你好")
    send_email("2104@qq.com","hello")
    send_sms("1885","hello","bybe")
```

```python
def outer(func): #outer编写完后得有一个参数，这个参数写成什么都没所谓
    def x(*args,**kwargs): #函数名写成什么也没所谓
        #在执行原函数前触发
        print("准备开始")
        value=func(*args,**kwargs)#接收原函数返回值
        print("执行结束")
        return value#把返回值return回去
@outer       
def send_wechat(body):
    print("微信",body)
    return 100
@outer
if __name__=='__main__':
    res=send_wechat("你好")#正常是先执行函数的内容，输出 “微信 你好”，然后再把返回值返还给res
    print(res)
```

### class(类)

#### 初识对象

理解使用对象完成数据组织的思路
在程序中可以做到和生活中那样，设计表格，生产表格，填写表格的组织形式

- 在程序中设计表格，我们称之为：设计类(class)

```python
class Student:
    name=None #记录学生姓名，在类的内部定义变量，用变量帮助我们记录数据
```

- 在程序中打印生产表格，我们称之为：创建对象

```python
#基于类创建对象
stu_1=Student() #通过类名带上一个括号就可以得到一个对象
stu_2=Student()
```

- 在程序中填写表格，我们称之为：对象属性赋值

```python
stu_1.name="小湉"  #为学生1对象赋予名称属性值
stu_2.name="小楚"  #为学生2对象赋予名称属性值
```

程序中对象被创建出来，就可以使用它，为对象内的属性进行赋值，比如我们构建出来的对象里面有一个叫做name的变量，我们在设计类的时候提供了name变量用来记录学生姓名，所以设计的时候有这个信息，拿到对象之后，可以通过对象.变量名的形式，为它赋予具体的值

```python
#1. 设计一个类（类比生活中，设计一张登记表）
class Student:
    name=None       #记录学生姓名
    gender=None     #记录学生性别
    nationality=None#记录学生国籍
    native_place=None#记录学生籍贯
    age=None        #记录学生年龄

#2. 创建一个对象（类比生活中，打印一张登记表）
stu_1=Student()
#3. 对象属性进行赋值（类比生活中：填写表单）
stu_1.name="小湉"
stu_1.name="女"
#3. 获取对象中记录的信息
print(stu_1.name)
```

#### 类的成员方法

class 类名称：（class是关键字，表示要定义类了）
类的属性（类的属性，即定义在类中的变量）（成员变量）
类的行为（类的行为，即定义在类中的函数）（成员方法）

创建对象的语法：
对象=类名称()

> 类里面包含两个，一是属性（数据），二是行为（函数），

定义一个函数：

```python
class student:
    name=None
    age=None

    def say_hi(self)：
    print(f"Hi大家好，我是{self.name}") #相当于给类提供了一个行为，这个行为就是一个写在类里面的函数
```

其中，类中定义的属性（变量），我们称之为：成员变量。类中定义的行为（函数），我们称之为成员方法。
从此开始，定义在类内部的函数，我们就称之为方法了
函数就是写到类外面的
方法就是类内部的函数

> 在类中定义成员方法和定义函数基本一致，但仍有细微差别：

```python
def 方法名（self,形参1，.....,形参N）:
    方法体
```

可以看到，在方法定义的参数列表中，有一个self关键字
self关键字是成员方法定义的时候，必须填写的
作用：

- 它用来表示类对象自身的意思
- 当我们使用类对象调用方法，self会自动被python传入
- 在方法内部，想访问成员变量，必须使用self

self关键字，尽管在参数列表中，但是传参的时候可以忽略它

```python
class student:
    name=None
def say_hi(self):
    print("Hello 大家好")
def say_hi2(self,msg):
    print(f"Hello 大家好,{msg}")

stu=student()
stu.say_hi()                        #调用的时候无需传参
stu.say_hi2("nice to meet you")     #调用的时候，需要穿msg参数
```

可以看到，在传入参数的时候，self是透明的，可以不用理会它

```python
#定义一个带有成员方法的类
class Student:
    name=None

    def say_hi(self):
        print(f"大家好，我是{self.name}，请大家多多关照")

#得到一个学生类的类对象
stu=Student()
stu.name="小湉"
stu.say_hi() #需要带有括号，调用的时候不需要传self

stu2=Student()
stu2.name="小楚"
stu2.say_hi() 
```

```python
#定义一个带有成员方法的类
class Student:
    name=None

    def say_hi(self,msg):
        print(f"大家好，我是{self.name}，{msg}") #想要访问成员属性，必须使用self这个关键字哦



stu2=Student()
stu2.name="小楚"
stu2.say_hi("很高兴认识大家！") 
```

类和成员方法的定义语法

```python
class 类名称：
    成员变量

def 成员方法(self,参数列表)：
    成员方法体

对象=类名称()
```

#### 类和对象

##### 掌握使用类描述现实世界事物的思想

现实世界中的事物总归可以归纳成两个特征，一个是属性，一个是行为
现实世界中的事物有属性和行为，类也有属性和行为
使用程序中的类，可以完美描述现实世界的事物

##### 面向对象编程

设计类，基于类创建对象，由对象做具体的工作

```python
#设计一个闹钟类
class Clock:
    id=None   #序列化
    price=None#价格

def ring(self):
        print("闹钟响了！")
        import winsound
        winsound.Beep(2000,3000)

# 构建两个闹钟对象并让其工作
clock1=Clock()
clock1.id=003032
clock1.price=19.99
print(f"闹钟1的ID是：{clock1.id}，价格是：{clock1.price}")
clock1.ring()
```

#### 构造方法

python类可以使用：_init_()方法，称之为构造方法

- 在创建类对象（构造类）的时候，会自动执行。
- 在创建类对象（构造类）的时候，会传入参数自动传递给_init_方法使用。

```python
class Student:
    name=None
    age=None
    tel=None #可以省略

def __init__(self,name,age,tel):
    self.name=name
    self.age=age
    self.tel=tel
    print("Student类创建了一个对象")

stu=student("小湉"，19，"18500")
print(stu.name)
print(age)
print(tel)
```

#### 魔术方法

掌握几种常用的类内置方法

__init__构造方法，是python类内置的方法之一。这些内置方法各有各的特殊功能，这些内置方法我们称之为：魔术方法
学习：

1. __str__字符串方法
2. __lt__小于大于符号比较
3. __le__小于等于，大于等于符号比较
4. __eq__ ==符号比较

__str__字符串方法

```python
class student:
    def __init__(self,name,sge):
        self.name=name
        self.age=age

student=student("aa",11)
print(student)      #结果：<__main__student object at oxooooo22ooCFD740>
print(str(student)) #结果：<__main__student object at oxooooo22ooCFD740>
#当类对象需要被转换为字符串之时，会输出如上结果（内存地址）
```

内存地址没有多大作用，我们可以通过__str__方法，控制类转换为字符串的行为

```python
class student:
    def __init__(self,name,sge):
        self.name=name
        self.age=age

def __str__(self):
    return f"student类对象，name={self.name},age={self.age}" #不写就输出内存地址，写了就输出你给的形式

student=student("aa",11)
print(student)     #结果：student类对象，name=aa,age=11
print(str(student))#结果：student类对象，name=aa,age=11
```

 __lt__小于大于符号比较

```python
class student:
    def __init__(self,name,sge):
        self.name=name
        self.age=age

stu1=student("aa",11)
stu2=student("bb",13)
print(stu1<stu2)    #会报错，当前这个类定义的时候没有提供比较的功能，会报错
```

```python
class student:
    def __init__(self,name,sge):
        self.name=name
        self.age=age

def __lt__(self,other):
    return self.age<other.age

stu1=student("aa",11)
stu2=student("bb",13)
print(stu1<stu2)    #结果：：True
print(stu1>stu2)    #结果：：False
```

- 注释的快捷键是：ctrl+/

 __le__小于等于，大于等于符号比较

```python
class student:
    def __init__(self,name,sge):
        self.name=name
        self.age=age

def __le__(self,other):
    return self.age<other.age

stu1=student("aa",11)
stu2=student("bb",13)
print(stu1<=stu2)    #结果：：True
print(stu1>=stu2)    #结果：：False
#相等的话都是true
```

 __eq__ ==符号比较

```python
class student:
    def __init__(self,name,sge):
        self.name=name
        self.age=age

def __eq__(self,other):
    return self.age==other.age

stu1=student("aa",11)
stu2=student("bb",13)
print(stu1==stu2)    #ture
#相等的话都是true
```

#### 正则表达式

1. 了解什么是正则表达式
2. 掌握re模块的基础使用

正则表达式，又称规则表达式（regular expression）,是使用单个字符串来描述，匹配磨个句法规则的字符串，常被用来检索，替换那些符合某个模式(规则)的文本

正则表达式就是使用：字符串定义规则，并通过规则去验证字符串是否匹配
比如验证一个字符串是否是符合条件的电子邮箱地址，只需要配置好正则规则，即可匹配任意邮箱。

如果不使用正则，使用if、else来对字符串做判断很困难

正则的三个基础方法
python正则表达式，使用re模块，并基于re模块中三个基础的方法来做正则匹配
分别是：
match
search
findall

- re.match(匹配规则，被匹配字符串)
从被匹配字符串开头进行匹配，匹配成功返回匹配对象（包含匹配的信息），匹配不成功返回空

```python
s='python aaa python bbb python ccc'

result=re.match('python',s)
print(result)
print(result.span())#(0,6)
print(result.group())#python
```

```python
s='1python aaa'

result=re.match('python',s)
print(result)#None
#从开头进行匹配，如果连开头都不匹配，后面压根不关心
```

- re.search(匹配规则，被匹配字符串)
搜索整个字符串，找出匹配的。从前向后，找到第一个以后，就停止，不会继续向后,只找一个

```python
s='1python aaa 1python aaa'

result=re.search('python',s)
print(result)
print(result.span())#(1,7)
print(result.group())#python
```

整个字符串都找不到的话，返回None

- re.findall(匹配规则，被匹配字符串)
匹配整个字符串，找出全部匹配项

#### 正则表达式元字符匹配

前面知识进行了最基础的字符串匹配，正则最强大的功能在于元字符匹配规则

单字符匹配：

- . :匹配任意一个字符（除了\n）,\. 匹配点本身
- []:匹配【】中列举的字符
- \d:匹配数字，即0~9
- \D:匹配非数字
- \s:匹配空白，即空格，tab键
- \S:匹配非空白（大写的s）
- \w:匹配单词字符，即a-z,A-Z,0-9,_
- \W:匹配非单词字符

```python
s="1python @@aaa ## bb33"

result=re.findall(r'\d',s)#带上r就表明，这个字符串里的转义字符无效，没有特殊功能就是普通字符
print(result)
```

- 找出特殊字符
\W(匹配非单词字符)

- 找出全部英文字符
[a-zA-Z]

- 也可以指定单个字符
[aceDCD123]

数量匹配：

- *：匹配前一个规则的字符出现0次至无数次
- +：匹配前一个规则的字符出现1次至无数次
- ?: 匹配前一个规则的字符出现0次或1次
- {m}:匹配前一个规则的字符出现m次
- {m,}:匹配前一个规则的字符出现最少m次
- {m,n}:匹配前一个规则的字符出现m到n次

边界匹配：

- ^ :匹配字符串开头
- & :匹配字符串结尾
- \b :匹配一个单词的边界
- \B :匹配非单词边界

分组匹配：

|: 匹配左右任意一个表达式
():将括号中字符作为一个分组

中括号限定内容，大括号限定长度

#### 列表推导式

列表推导式，又称为列表解析式

主要结构：
[变量 for 变量 in iterable(可迭代对象)]
例如： [i for i in range(0,100)]
可以在列表中放入任意类型的对象，返回结果将是一个新的列表
再复杂一点会配合if判断语句使用
在这个以if和for语句为上下文的表达式运行完成之后产生将会产生一个你所需要的列表

列表推导式从左到右依次递进，各语句之间是嵌套关系

```python
#常规写法
list_1=[]
for x in range(1,10):
    list_1.append(x)
print(list_1)
```

```python
#列表推导式
list_1=[x for x in range(1,10)]
print(list_1)
```

列表在运算公式中的使用

```python
#常规写法2
list_2=[]
for x in range(1,10):
    list_2.append(x*x)
print(list_2)
```

```python
#列表推导式
list_2=[x*x for x in range(1,10)]
print(list_2)

```

难一点（包含判断和筛选）

```python
#常规写法3
list_3=[]
for x in range(1,10):
    if x%2==0:
        list_3.append(x)
print(list_3)
```

```python
#列表推导式
list_4=[x for x in range(1,10) if x%2==0]
print(list_4)
```

更难（循环嵌套）

```python
#常规写法
list_5=[[1,2,3],[4,5,6],[7,8,9]]
list_6=[]
for y in list_5:
    for x in y:#y是每一个小列表
        if x%2==0:
            list_6.append(x)
print(list_6)
```

```python
list_5=[[1,2,3],[4,5,6],[7,8,9]]
list_6=[x for y in list_5 for x in y if x%2==0]
print(list_6)
```

#### 类型注解

##### 变量的类型注解


pyCharm无法通过代码确定应传入什么类型，我们需要使用类型注解

类型注解主要功能：
帮助第三方工具对代码进行类型判断，协助做代码提示
帮助开发者自身进行类型注释

支持：
变量的类型注解
函数（方法）形参和返回值的类型注解

- 为变量设置类型注解
基础语法：变量：类型

```python
#基础数据类型注解
var_1:int=10
var_2:float=3.14
var_3:bool=True
var_4:str="iloveyou"
```

```python
#类对象类型注解
class student:
    pass
satu:student=studen()
```

```python
#基础容器类型注释
my_list:list=[1,2,3]
my_tuple:tuple=(1,2,3)
my_set:set={1,2,3}
my_dict:dict={"itheima":666}
myst:str="iloveyou"
```

```python
#容器类型详细注解
my_list:list[int]=[1,2,3]
my_tuple:tuple:tuple[str,int,bool]=("itheima",666,True)
my_set:set[int]={1,2,3}
my_dict:dict[str,int]={"itheima":666} #第一个位置是key,第二个位置是value
```

在注释中进行类型注释：
除了使用变量：类型，这种语法做注释外，也可以在注释中进行类型注解
语法：#type:类型

```python
class student:
    pass
var_1=random.randint(1,10) #type:int
var_2=json.loads(data)     #type:dict[str,int]
var_3=func()               #type:student
```

一般无法直接看出变量类型之时会添加变量的类型注解

> 类型注解并不会对真正的类型做验证和判断，也就是，类型注解仅仅是提示性的，不是决定性的
> 注解写错代码不会报错

##### 函数和方法类型注解

1. 掌握为函数（方法）形参进行类型注解
2. 掌握为函数（方法）返回值进行类型注解

函数和方法的形参类型注解语法：

```python
def 函数方法名（形参名：类型，形参名：类型，......）:
    pass
```

```python
def add(x:int,y:int):
    return x+y
```

```python
def func(data:list):
    pass
```

函数（方法）的类型注解-返回值注解

```python
def 函数方法名（形参名：类型，形参名：类型）->返回值类型：
    pass
```

##### Union联合类型注解

1. 理解Union类型
2. 掌握使用Union进行联合类型注解

```python
from typing import Union    #必须先导包

my_list:list[Union[str,int]]=[1,2,"ab","ss"]

my_dict:dict[str,Union[str,int]]={"name":"tt","age":31}
```

Union联合类型注解，在变量注释，函数（方法）形参和返回值注解中，均可使用

```python
def fun(data:Union[int,str])->Union[int,str]:
    pass
```

#### 迭代器和生成器

##### for loop 和迭代器

在for loop实现背后有两个核心概念：可迭代对象（iterable），迭代器(interator)
可迭代对象（iterable）：一个对象，可以一个个的返回他的成员。
for loop 里面，in 后面那个东西必须是一个iterable可迭代对象
iterator是一个表示数据流的对象，可以使用next函数，不断地从这个对象里面获取新的数据
interable更像是数据的保存者，他是可以没有状态的，他可以完全不知道iterator数到哪，他需要有能力产生一个iterator,iterator一定是有状态的，但是他并不需要实现一个container

##### 生成器

生成器函数和生成器对象

g=gen(5),把gen叫做生成器函数，g叫做生成器对象
调用一个生成器函数会生成一个生成器对象，当g=gen(5),他不会返回值，而会返回一个生成器对象，保存到g里，只有当你对这个生成器对象使用next函数的时候，他才开始真正运行他的函数本体










