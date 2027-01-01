import random

#родительский класс для всех сущностей
class Entity:
    #определение параметров при создании объекта
    def __init__(self, name = None, type_obj = None, hp = None, defender = 0, damage = None, inventory = None, counter = 0):
        self.name = name
        self.type_obj = type_obj
        self.hp = hp
        self.nominal_hp = hp
        self.defender = defender
        self.damage = damage
        self.counter = counter
        self.inventory = inventory

        #Container for entity effects
        self.effects = []

        #словарь хранящий статусы действий
        self.status_action = {
            "attack":False,
            "defender action":None,
            "ult":None
        }

    #Метод подсчета наносимого урона с учетом предметов (пока незадействован)
    def total_dmg(self):
        if self.inventory is not None and self.inventory.items_slots["weapon"] is not None:
            return self.damage + self.inventory.items_slots["weapon"].dmg
        else:
            return self.damage

    #func take damage from all effects on self object
    def take_damage_effects(self):
        for index in range(len(self.effects)):
            self.effects[index].using()

            if self.effects[index].exists is False:
                self.effects.pop(index)

    #func take damage with using protection
    def total_take_damage(self, dmg_received):
        if self.inventory is not None and self.inventory.items_slots["armor"] is not None:
            absorbed = min(self.inventory.items_slots["armor"].defender, dmg_received * 0.4)
            self.inventory.items_slots["armor"].defender -= absorbed
            res = dmg_received - absorbed

            if res > 0:
                absorbed = min(self.defender, res)
                self.defender -= absorbed
                return res - absorbed
            else:
                return res
        else:
            absorbed = min(self.defender, dmg_received * 0.4)
            self.defender -= absorbed
            return dmg_received - absorbed


    #Метод получения урона и вычитания из хп, его суммы
    def take_damage(self, dmg_received, enemy):
        #Цикл проверки есть ли защита у сущности и выбор ответного действия на атаку
        while True:
            #Сама проверка активной защиты у сущности
            if self.status_action["defender action"] is True:
                print(f"{self.name} заблокировал удар, который должен был нанести {dmg_received} урона.")
                enemy.counter = 0
                self.status_action["defender action"] = None
                return
            elif self.status_action["defender action"] is False:
                break

            #Поверка кем является сущность по типу и соответственно, игрок сам вводит вариант действия, а если сущность является с ии, то выполняется алгоритм ии
            if self.type_obj == "player":
                try:
                    choice = int(input(f"{enemy.name} готовится нанести удар, но вы можете заблокировать его. Блокировать? 1 - да, 2 - нет: "))
                except ValueError:
                    print("Неверный ввод. Вы должны указать число в выборе")
                    continue
            else:
                choice = self.bot.answer()

            #проверка выбора ответа на атаку
            if choice == 1:
                self.defender_func(enemy)
            elif choice == 2:
                break
            else:
                print("Неверный ввод. Ведите только представлений выбор.")

        #Если защита не активировалась, то идёт нанесение урона (будет немного доработано)
        if self.status_action["defender action"] is None:
            res = self.total_take_damage(dmg_received)
            self.hp -= res
            print(f"{enemy.name} наносит {res} урона. У вас осталось {self.hp} здоровья.")
            enemy.counter += 1
        elif self.status_action["defender action"] is False:
            double_dmg = self.total_take_damage(dmg_received * 2)
            self.hp -= double_dmg
            print(f"Так как вы не смогли применить защиту, {enemy.name} наносит {double_dmg} урона. У вас осталось {self.hp} здоровья.")

            self.status_action["defender action"] = None
            enemy.counter += 1

        self.take_damage_effects()

    #func protection
    def defender_func(self, entity):
        #random choice
        choice = random.randint(1, 100)
        #check protection status
        if choice >= 65:
            self.status_action["defender action"] = True
            print(f"{self.name} поставил защиту.")
        else:
            self.status_action["defender action"] = False
            print(f"{self.name} не удалось поставить защиту.")

        if entity.status_action["defender action"] is True:
            self.hp += 5

    #Каркас ультимейта для сущностей
    def ult(self, entity):
        print(f"У {self.name} отсутствует ульта")

    #Каркас метода алгоритма атаки сущностей
    def auto_action(self, enemy):
        pass

    #Метод вывода статистики сущности которая передаётся в качестве параметра
    @staticmethod
    def output_info(entity):
        if entity.inventory is not None and entity.inventory.items_slots["armor"] is not None:
            armor = entity.inventory.items_slots["armor"].defender
        else:
            armor = None

        if entity.effects:
            effects_text = "\n".join(f"- {effect.name_effect}" for effect in entity.effects)
        else:
            effects_text = "Effects is none."

        print(f"""
                Информация {entity.name}
                -HP: {entity.hp}
                -Damage: {entity.damage}
                -Protection: {entity.defender}
                -Armor protection: {armor}
                                Effects:
                {effects_text}
                """)