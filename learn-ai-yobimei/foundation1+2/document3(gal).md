# 文档

## 题目

### 拆分代码到三个不同的py文件中

就是不要把所有代码都写在一个文件里，把功能分开，放进至少 3 个 .py 文件
story.py:角色类、对话、礼物、好感度、剧情选项
manage.py:好感度管理、礼物判断、游戏操作逻辑
game.py:主循环、输入输出、启动游戏
先把原来的一整块代码按功能复制到不同文件，再用 `import` 连接起来。

### affinity为好感度

### 记住要补Type Hint

例如将原来的`def __init__(self, name, role, affinity=0):`改成`def __init__(self, name: str, role: str, affinity: int = 0) -> None:`
为何返回值类型是None:因为 `__init__()` 这个函数只负责初始化对象，不返回任何数据，所以返回值类型写成 `None`

## 遇到的困难

1. 根据好感的不同或者对话次数的不同设置不同的对话及选项


2. 送礼物逻辑
最先想到的是用if语句判断是哪个女生，然后不同礼物不同好感度

```python
if self.name=="学姐":
            if gift=="鲜花":
                self.change_affinity(10)
            elif gift=="编程笔记":
                self.change_affinity(5)
            elif gift=="奶茶":
                self.change_affinity(20)
            elif gift=="奇怪的石头":
                self.change_affinity(-10)
            elif gift=="精致的钢笔":
                self.change_affinity(20)
            elif gift=="可爱玩偶":
                self.change_affinity(10)
            elif gift=="夜宵外卖":
                self.change_affinity(0)
```

但是这样未免过于麻烦且没有用到GIFT_EFFECTS，这是一个嵌套字典
要先判断礼物是不是在GIFT_EFFECTS里，如果在，就取出当前礼物对应的小字典，即这个礼物对应的好感度规则，然后再判断当前名字角色是否在这个礼物的规则里，如果在，取出对应的好感度，最后把对应的好感度变化传给change_affinity()
3. 如何正确调用talk,理解self.current_target.talk()
self.current_target：当前正在攻略的角色,比如学姐，小白或者姐姐
talk()：调用这个角色的对话函数
4. 如何自然调用check_ending()
在每次更新好感度的时候调用，把这个check_ending()写进change_affinity()里
5. 出现运行错误情况
你要做什么？
1和她聊天
2送她礼物
3查看好感度
4离开（退出游戏）
请输入选项：1
你正在和学姐对话...
学姐：「你是新来的吧？画画过吗？」
选项 A:「其实我更擅长写代码，但我愿意试试画画。」
选项 B:「画画？那种小孩子的东西我可没兴趣。」
请选择 A 或 B:A
学姐 的好感度变化 5 -> 当前好感度：5
无效输入，请重新选择。
错误在于我是用的是多个独立if

```python
if choice=="1":
                self.your_choice.talk()
                

            #输入 2----
            if choice=="2":
                print("你想送她什么礼物？")
                your_gift=input("请输入礼物名称（鲜花、编程笔记、奶茶、奇怪的石头、精致的钢笔、可爱玩偶、夜宵外卖）：")
                self.your_choice.give_gift(your_gift)


            #输入 3----
            if choice=="3":
                print(f"{self.your_choice.name} 的当前好感度为：{self.your_choice.affinity}")



            if choice == "4":
                print("你选择离开，游戏结束。")
                sys.exit(0)

            else:
                print("无效输入，请重新选择。")
```

而没有使用一个完整的 if/elif/else链，所以“1”不满足“2”，“3”，“4”，最后还是进入了else
6. 解决完问题5，直接结束程序，还是不正确
建议用talk_count控制“第几组对话”
并且将多段好感度判断改成if/elif/else

