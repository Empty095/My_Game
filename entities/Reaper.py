from entities.Entity import Entity
from entities.bot.Bot import Bot
from GameEffects.effects import Effect

class Reaper(Entity):
    def __init__(self, name = "Reaper", type_obj = "entity", hp = 150, defender = 75, damage = 25):
        super(Reaper, self).__init__(name, type_obj, hp, defender, damage)
        self.status_action["ult"] = False
        self.bot = Bot(self)

    def auto_action(self, enemy):
        if self.counter >= 6:
            self.status_action["ult"] = True

        self.bot.medium_level(enemy)

    def ult(self, entity):
        if self.counter >= 6:
            print("Жнец отводит косу назад... Кровь с поля боя начинает парить в виде капель вокруг него и собирается на его лезвии косы.\n"
                  "Он собирается нанести удар в режиме жнеца, но ты можешь блокировать удар.")
            entity.take_damage(self.total_dmg(), self)

            entity.defender *= 0.4
            bleeding = Effect(entity, "bleeding")
            entity.effects.append(bleeding)

            print(f"{self.name} перешел в режим жнеца и нанес удар косой. Его атака наложила на {entity.name} статус {bleeding.name_effect} и забрала 40% собственной защиты {entity.name}")
            self.counter = 0
            self.status_action["ult"] = False
        else:
            print(f"Условия ультимейта не выполнены. Нанесите ещё {6 - self.counter} для возможности применения."
                  f"Так как условия для перехода в режим жнеца не выполнены, удар был обычным.")
            entity.take_damage(self.total_dmg(), self)