from abc import ABC, abstractmethod
from random import randrange, randint


class Map():

    def __init__(self, width, heigth):
        self.width = width
        self.heigth = heigth
        self.mapping = {}

    def random_position(self):
        x = randrange(self.width)
        y = randrange(self.heigth)
        return (x, y)


class Entity(ABC):  # Корневой абстрактный класс для всех существ и объектов существующих в симуляции.

    def __init__(self, position):
        self.place = position


class Grass(Entity):  # Ресурс для травоядных

    def __str__(self):
        return f"Трава"


class Rock(Entity):  # Статичные объектиы

    def __str__(self):
        return f"Камень"


class Tree(Entity):  # Cтатичные объекты

    def __str__(self):
        return f"Дерево"


class Creature(Entity):

    def __init__(self, place, speed, health_point):
        super().__init__(place)
        self.speed = speed
        self.health_point = health_point

    @abstractmethod
    def make_move(self):
        pass


class Herbivore(Creature):  # Травоядное стремится найти ресурс, может потратить ход на движение к траве или поглощение травы.

    def make_move(self):
        pass

    def __str__(self):
        return f"Травоядный"


class Predator(Creature):

    def __init__(self, place, speed, health_point, damage):
        super().__init__(place, speed, health_point)
        self.damage = damage

    def make_move(self):
        pass

    def __str__(self):
        return "Хищник"


class Action():

    pass


class Simulation():

    def __init__(self):

        self.world_map = Map(9, 9)
        self.count = 0
        self.init_actions = {}
        self.turn_actions = {}

    def creat_map(self):

        type_obj = [
            (Grass, 5, 8, {}),
            (Rock, 3, 5, {}),
            (Tree, 3, 4, {}),
            (Herbivore, 4, 6, {"speed": 1, "health_point": 2}),
            (Predator, 1, 3, {"speed": 1, "health_point": 2, "damage": 1})
            ]

        rrow = []
        for y in range(self.world_map.heigth):
            for x in range(self.world_map.width):
                if (x, y) not in self.world_map.mapping:
                    rrow.append((x, y))

        for object_class, min_count, max_count, extra_args in type_obj:
            count = randint(min_count, max_count)

            for _ in range(count):
                if rrow:
                    position = rrow.pop(randrange(len(rrow)))
                    self.world_map.mapping[position] = object_class(position, **extra_args)

    def move_counter(self):
        pass

    def render(self):
        for y in range(self.world_map.heigth):
            row = []
            for x in range(self.world_map.width):
                mapp = self.world_map.mapping.get((x, y), "-")
                row.append(str(mapp))
            print(" ".join(row))

    def next_turn(self):
        self.count += 1
        self.render()
        return self.count

    def start_simulation(self):
        pass

    def pause_simulation(self):
        pass



if __name__ == "__main__":

    start = Simulation()
    start.creat_map()
    start.render()
    for _ in range(2):
        print(start.next_turn())
        
    
