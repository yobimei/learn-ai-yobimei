import random


class Pet:
    def __init__(self, name: str, kind: str):
        self.name = name
        self.kind = kind
        self.fullness = 70
        self.happiness = 70
        self.energy = 70
        self.love = 30

    def __str__(self) -> str:
        return (
            f"{self.kind} {self.name}："
            f"饱食度 {self.fullness}，"
            f"快乐值 {self.happiness}，"
            f"体力 {self.energy}，"
            f"好感度 {self.love}"
        )

    def check_status(self) -> None:
        if self.fullness < 25:
            print(f"{self.name} 人家饿了嘛。")
        elif self.happiness < 25:
            print(f"{self.name} 好无聊，想和你玩。")
        elif self.energy < 25:
            print(f"{self.name} 好累呀，想睡觉。")
        else:
            print(f"{self.name} 好开心呀。")

    def feed(self) -> None:
        if self.fullness >= 100:
            print(f"{self.name} 好饱呀，不想吃了。")
            return

        food = random.randint(12, 20)
        self.fullness = min(100, self.fullness + food)
        self.energy = max(0, self.energy - 3)
        self.love = min(100, self.love + 3)

        print(f"你喂了 {self.name}，饱食度增加 {food}。")

    def play(self) -> None:
        if self.energy < 15:
            print(f"{self.name} 太累了，不想玩。")
            return

        if self.fullness < 15:
            print(f"{self.name} 太饿了，没有力气玩。")
            return

        fun = random.randint(10, 18)
        self.happiness = min(100, self.happiness + fun)
        self.energy = max(0, self.energy - 12)
        self.fullness = max(0, self.fullness - 8)
        self.love = min(100, self.love + 5)

        print(f"你和 {self.name} 玩了一会儿，快乐值增加 {fun}。")

    def rest(self) -> None:
        recover = random.randint(12, 18)
        self.energy = min(100, self.energy + recover)
        self.fullness = max(0, self.fullness - 5)

        print(f"{self.name} 休息了一会儿，体力恢复 {recover}。")

    def check_love(self) -> None:
        if self.love >= 100:
            print(f"{self.name} 已经非常喜欢你啦！")
