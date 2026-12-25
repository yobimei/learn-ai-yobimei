from pet import Pet


class PetGame:
    def __init__(self):
        self.pet = None

    def choose_pet(self) -> None:
        print("请选择一只宠物：")
        print("1. 小狗")
        print("2. 小猫")
        print("3. 小企鹅")

        choice = input("输入数字：")

        if choice == "1":
            self.pet = Pet("豆豆", "小狗")
        elif choice == "2":
            self.pet = Pet("咪咪", "小猫")
        elif choice == "3":
            self.pet = Pet("企鹅", "小企鹅")
        else:
            print("选择无效，默认选择小狗。")
            self.pet = Pet("豆豆", "小狗")

        print(f"你选择了 {self.pet.kind} {self.pet.name}！")

    def show_menu(self) -> None:
        print("\n===== 宠物照顾菜单 =====")
        print("1. 喂食")
        print("2. 逗它玩")
        print("3. 让它休息")
        print("4. 查看状态")
        print("5. 退出游戏")

    def run(self) -> None:
        self.choose_pet()

        while True:
            self.show_menu()
            choice = input("请输入数字：")

            if choice == "1":
                self.pet.feed()
            elif choice == "2":
                self.pet.play()
            elif choice == "3":
                self.pet.rest()
            elif choice == "4":
                print(self.pet)
                self.pet.check_status()
            elif choice == "5":
                print("游戏结束，再见！")
                break
            else:
                print("输入无效，请重新选择。")

            self.pet.check_love()
