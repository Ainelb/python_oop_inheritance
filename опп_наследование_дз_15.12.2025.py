# Task 1:
# class Device:
#     def __init__(self, device_info):
#         self.__device_info = device_info
#
#     def whichDevice(self):
#         print(f"Это устройство: {self.__device_info}")
#
# class CoffeeMachine(Device):
#     def __init__(self, device_info, coffee_machine_info):
#         super().__init__(device_info)
#         self.__coffee_machine_info = coffee_machine_info
#
#     def makeCoffee(self):
#         print(f'Кофемашина готовит кофе: {self.__coffee_machine_info}')
#
# class Blender(Device):
#     def __init__(self, device_info, blender_info):
#         super().__init__(device_info)
#         self.__blender_info = blender_info
#
#     def blend(self):
#         print(f'Блендер измельчает: {self.__blender_info}')
#
# class MeatGrinder(Device):
#     def __init__(self, device_info, meat_grinder_info):
#         super().__init__(device_info)
#         self.__meat_grinder_info = meat_grinder_info
#
#     def grindMeat(self):
#         print(f'Мясорубка перемалывает: {self.__meat_grinder_info}')
#
# coffee = CoffeeMachine('кофемашина', 'эспрессо')
# blender = Blender('блендер', 'фрукты')
# grinder = MeatGrinder('мясорубка', 'мясо')
#
# coffee.whichDevice()
# coffee.makeCoffee()
#
# blender.whichDevice()
# blender.blend()
#
# grinder.whichDevice()
# grinder.grindMeat()

# Task 2:
# class Ship:
#     def __init__(self, name):
#         self.name = name
#
#     def sail(self):
#         print(f"{self.name} выходит в море")
#
#     def info(self):
#         print(f"Корабль: {self.name}")
#
#
# class Frigate(Ship):
#     def __init__(self, name, missiles):
#         super().__init__(name)
#         self.missiles = missiles
#
#     def attack(self):
#         print(f"Фрегат {self.name} запускает {self.missiles} ракет")
#
#
# class Destroyer(Ship):
#     def __init__(self, name, guns):
#         super().__init__(name)
#         self.guns = guns
#
#     def fire(self):
#         print(f"Эсминец {self.name} ведёт огонь из {self.guns} орудий")
#
#
# class Cruiser(Ship):
#     def __init__(self, name, aircraft):
#         super().__init__(name)
#         self.aircraft = aircraft
#
#     def deploy_aircraft(self):
#         print(f"Крейсер {self.name} запускает {self.aircraft} летательных аппарата")
#
# frigate = Frigate('Адмирал Горшков', 16)
# destroyer = Destroyer(' Arleigh Burke', 96)
# cruiser = Cruiser('Тикондерога', 2)
#
# frigate.info()
# frigate.sail()
# frigate.attack()
#
# destroyer.info()
# destroyer.sail()
# destroyer.fire()
#
# cruiser.info()
# cruiser.sail()
# cruiser.deploy_aircraft()

# Task 3:
# import math
#
# class Square:
#     def __init__(self, side):
#         self.side = side
#
#     def square_area(self):
#         return self.side ** 2
#
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#
#     def circle_area(self):
#         return math.pi * self.radius ** 2
#
# class CircleInSquare(Square, Circle):
#     def __init__(self, side):
#         Square.__init__(self, side)
#         Circle.__init__(self, side / 2)
#
#     def info(self):
#         print(f'Сторона квадрата: {self.side}')
#         print(f'Радиус окружности: {self.radius}')
#         print(f'Площадь квадрата: {self.circle_area():.2f}')
#         print(f'Площадь окружности: {self.circle_area():.2f}')
#
# shape = CircleInSquare(10)
# shape.info()

# Task 4:
# class Wheels:
#     def __init__(self, count):
#         self.count = count
#
#     def wheels_info(self):
#         print(f'Количество колёс: {self.count}')
#
# class Engine:
#     def __init__(self, power):
#         self.power = power
#
#     def engine_info(self):
#         print(f'Мощность двигателя: {self.power}')
#
# class Doors:
#     def __init__(self, doors_count):
#         self.doors_count = doors_count
#
#     def doors_info(self):
#         print(f'Количество дверей: {self.doors_count}')
#
# class Car(Wheels, Engine, Doors):
#     def __init__(self, wheels, power, doors):
#         Wheels.__init__(self, wheels)
#         Engine.__init__(self, power)
#         Doors.__init__(self, doors)
#
#     def car_info(self):
#         print('Автомобиль: ')
#         self.wheels_info()
#         self.engine_info()
#         self.doors_info()
#
# car = Car(4, 150, 4)
#
# car.car_info()

# Task 5:
import json

class Shape:
    def show(self):
        print('Фигура')

    def save(self, file):
        pass

    def load(self, data):
        pass

class Square(Shape):
    def __init__(self, x, y, side):
        self.x = x
        self.y = y
        self.side = side

    def show(self):
        print(f'Square: ({self.x}, {self.y}), side = {self.side}')

    def save(self, file):
        file.write(f'Square {self.x} {self.y} {self.side}\n')

class Rectangle(Shape):
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def show(self):
        print(f"Rectangle: ({self.x}, {self.y}), width = {self.width}, height = {self.height}")

    def save(self, file):
        file.write(f"Rectangle {self.x} {self.y} {self.width} {self.height}\n")

class Circle(Shape):
    def __init__(self, cx, cy, radius):
        self.cx = cx
        self.cy = cy
        self.radius = radius

    def show(self):
        print(f"Circle: center ({self.cx}, {self.cy}), radius = {self.radius}")

    def save(self, file):
        file.write(f"Circle {self.cx} {self.cy} {self.radius}\n")


class Ellipse(Shape):
    def __init__(self, x, y, width, height):
        self.x = x
        self.y = y
        self.width = width
        self.height = height

    def show(self):
        print(f"Ellipse: ({self.x}, {self.y}), width = {self.width}, height = {self.height}")

    def save(self, file):
        file.write(f"Ellipse {self.x} {self.y} {self.width} {self.height}\n")

shapes = [
    Square(0, 0, 10),
    Rectangle( 5, 5, 20, 10),
    Circle(15, 15, 7),
    Ellipse(3, 3, 12, 8)
]

with open('shapes.txt', 'w') as file:
    for shape in shapes:
        shape.save(file)

loaded_shapes = []

with open('shapes.txt', 'r') as file:
    for line in file:
        data = line.split()

        if data[0] == 'Square':
            loaded_shapes.append(Square(int(data[1]), int(data[2]), int(data[3])))
        elif data[0] == "Rectangle":
            loaded_shapes.append(Rectangle(int(data[1]), int(data[2]), int(data[3]), int(data[4])))
        elif data[0] == "Circle":
            loaded_shapes.append(Circle(int(data[1]), int(data[2]), int(data[3])))
        elif data[0] == "Ellipse":
            loaded_shapes.append(Ellipse(int(data[1]), int(data[2]), int(data[3]), int(data[4])))

for shape in loaded_shapes:
    shape.show()
