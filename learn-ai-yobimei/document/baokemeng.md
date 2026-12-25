# 宝可梦

## 拆分

pokemon.py:先写宝可梦类，包括HP,攻击力，防御力，闪避率，属性技能等
skills.py:再写招式，伤害计算，状态效果，属性克制等
effects.py:写草，火，水，电等被动效果
play.py:最后写菜单，选宝可梦，战斗循环和玩家输入

## 解析代码

`from __future__ import annotations`:让类型注解延迟解析
`import skills`:导入skills.py整个文件
`from skills import Skill`:只从skills.py导入skill类
`from effects import Effect`:从effect.py里导入Effect类，用来表示属性被动效果
`self.statuses = []`:保存宝可梦身上的状态效果，比如烧伤、中毒、攻击提升等。一开始没有任何状态，所以是空列表。


