# 作业1和作业2作业3

## 作业1

### 任务2

1. 定义的函数中声明了返回值类型（-> int），所以这个函数必须返回一个整数，不能什么都不return，所以当骰子数非法时，不仅要print("骰子数非法")，也要返回一个整数，return 0.
2. 让类型注解延迟生效

```python
from __future__ import annotations
```

上面这个代码的作用是让类型注解延迟生效，先看下面的代码

```python
def choose_action() -> Action:
    ...

Action = Literal["attack", "defend", "special"]
```

函数先写了返回值类型，但是Action在后面才定义
正常情况下，Python看到->Action时，会去找Action，找不到，报错
用了from __future__ import annotations以后，它的意思是，类型注解不要马上检查，等整个文件都加载完以后再看。
所以这样即使Action写在函数后面，也不会立刻报错

可以把它理解成：没有这句话：写函数时就要马上知道 `Action` 是什么，有这句话：先把类型提示记下来，之后再统一检查
3. 从python的typing模块导入Literal类型，用来限定变量只能取指定的值

```python
from typing import Literal 
```

```python
Action = Literal["attack", "defend", "special"]
```

意思是Action这种类型，只能是"attack", "defend", "special"里面的其中一个
但是要注意：`Literal` 主要是给编辑器和类型检查工具看的
4. 是否直接造成暴击

```python
def check_critical_hit(base_damage: int) -> bool:
    """判断基础伤害是否达到暴击阈值。"""
    # TODO：当基础伤害大于等于 CRITICAL_HIT_THRESHOLD 时返回 True。
    if base_damage >=CRITICAL_HIT_THRESHOLD:
        return True
    else:
        return False
```

但这个函数本身不会直接造成暴击伤害，它只负责判断。后面调用它的代码会根据返回值决定要不要暴击
5. [失败] display_status 按要求输出格式
我的回答：

```python
def display_status(character_name: str, current_hp: int, max_hp: int) -> None:
    """输出角色状态，格式为：[角色名]HP: 当前生命值 / 最大生命值。"""
    # TODO：检查最大生命值是否合法，并使用 print() 输出角色状态。
    if max_hp >0:
        print(f"【{character_name}】HP： {current_hp} / {max_hp}")
```

标准答案：

```python
def display_status(character_name: str, current_hp: int, max_hp: int) -> None:
    """按照固定格式输出角色的生命值。"""
    if max_hp <= 0:
        raise ValueError("最大生命值必须大于零")#主动抛出一个异常，让程序报错并停止当前执行。

    shown_hp = max(0, min(current_hp, max_hp))
    print(f"[{character_name}]HP: {shown_hp} / {max_hp}"\)
```

min(current_hp, max_hp)意思为当前血量不能超过最大血量
max(0, ...)意思是血量不能小于0
min(a, b) 返回两个数中较小的那个。
min(a, b) 返回两个数中较小的那个。

错误在于没有用英文的中括号和冒号,以及冒号后面有空格，/前后都有空格
6. [失败] roll_dice 拒绝负数骰子数量
我的答案：

```python
def roll_dice(num_dice: int) -> int:
    """投掷指定数量的六面骰子并返回点数总和。"""
    # TODO：先处理非法骰子数量，再用 while 循环调用 random.randint(1, 6)。
    if num_dice !=3 and num_dice !=2:
        print("非法骰子数量")
        return 0
    total=0
    count=0
    while count<num_dice:
        total+=random.randint(1,6)
        count+=1
    return total
```

最开始以为应将if num_dice !=3 and num_dice !=2:改为if num_dice < 0:，
后面发现应该把
print("非法骰子数量")
        return 0
改成raise ValueError("骰子数量不能为负数")，主动抛出ValueError异常
7. [失败] 伤害函数拒绝非法数据/伤害函数处理代表性数据
我的答案：

```python
def calculate_final_damage(base_damage: int, defense_bonus: int) -> int:
    """用防御值抵消基础伤害，并返回不会小于零的最终伤害。"""
    # TODO：拒绝负数伤害或防御值，再计算 max(0, 基础伤害 - 防御值)。
    base_damage = base_damage-defense_bonus
    if base_damage<0 and defense_bonus<0:
        raise ValueError("基础伤害和防御值不能为负数")
    else:
        return max(0, base_damage)
```

将 and 改成 or 后通过伤害函数拒绝非法数据。
原话为：基础伤害或防御值为负数时，应抛出 ValueError
用的是或

不能把 base_damage = base_damage-defense_bonus放在最上面，否则一开始就改变值了
并且分开写基础伤害和防御值
8. 初始化
我的答案

```python
nagato_hp=0
nabiya_hp=0
```

应当nagato_hp = NAGATO_MAX_HP
    nabiya_hp = NABIYA_MAX_HP
9. \n  
换行，让输出和上一行分开
10. >>>
打印提示符号
11. 缩进
没有把行动弄进main方法的while循环
12. 调用import time










## 解释三角按钮

运行当前文件的按钮
旁边下拉可以选择运行、调试