from abc import ABC, abstractmethod
from random import randrange, randint
from collections import deque


class Map():

    def __init__(self, width, heigth):
        self.width = width
        self.heigth = heigth
        self.mapping = {}

    def random_position(self):
        x = randrange(self.width)
        y = randrange(self.heigth)
        return (x, y)

    def place_entity(self, position, entity):
        if position not in self.mapping:
            self.mapping[position] = entity
        else:
            raise ValueError('Ячейка уже занята')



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

        rrow = []

        type_obj = [
            (Grass, 5, 8, {}),
            (Rock, 3, 5, {}),
            (Tree, 3, 4, {}),
            (Herbivore, 4, 6, {"speed": 1, "health_point": 2}),
            (Predator, 1, 3, {"speed": 1, "health_point": 2, "damage": 1})
            ]

        for y in range(self.world_map.heigth):
            for x in range(self.world_map.width):
                if (x, y) not in self.world_map.mapping:
                    rrow.append((x, y))

        for object_class, min_count, max_count, extra_args in type_obj:
            count = randint(min_count, max_count)

            for _ in range(count):
                position = rrow.pop(randrange(len(rrow)))
                entity = object_class(position, **extra_args)
                self.world_map.place_entity(position, entity)

                #if rrow:
                 #   position = rrow.pop(randrange(len(rrow)))
                  #  self.world_map.mapping[position] = object_class(position, **extra_args)

    def move_counter(self):
        self.count += 1
        return self.count

    def render(self):
        for y in range(self.world_map.heigth):
            row = []
            for x in range(self.world_map.width):
                mapp = self.world_map.mapping.get((x, y), "-")
                row.append(str(mapp))
            print(" ".join(row))

    def next_turn(self):
        self.move_counter()
        self.render()
        return self.count

    def start_simulation(self):
        pass

    def pause_simulation(self):
        pass

    def bfs(self, obj, world_map, target):
        queue = deque([obj.place])
        route = {obj.place: None}
        final_route = []

        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]
        while queue:
            x, y = queue.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if not (0 <= nx < world_map.width and 0 <= ny < world_map.heigth):
                    continue

                if (nx, ny) in route:
                    continue

                if isinstance(world_map.mapping.get((nx, ny)), target):
                    route[(nx, ny)] = x, y
                    item = (nx, ny)

                    while item is not None:
                        final_route.append(item)
                        item = route[item]

                    final_route.reverse()
                    return final_route

                if not isinstance(obj, Predator):

                    if (nx, ny) not in world_map.mapping:
                        queue.append((nx, ny))
                        route[(nx, ny)] = (x, y)

                elif ((nx, ny) not in world_map.mapping or isinstance(world_map.mapping.get((nx, ny)), Grass)):
                    queue.append((nx, ny))
                    route[(nx, ny)] = (x, y)
        return None


if __name__ == "__main__":

    start = Simulation()
    start.creat_map()
    start.render()

    start.start_simulation()

    #for _ in range(2):
    #    print(start.next_turn())

    #straus = Herbivore((1, 0), 1, 1)

    #print(straus.place)

    #print(start.world_map.mapping)
