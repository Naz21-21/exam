from abc import ABC, abstractmethod
import math


# Інтерфейс
class IDrawable(ABC):
    @abstractmethod
    def draw(self):
        pass


# Базовий клас
class Shape(IDrawable):
    @abstractmethod
    def calculate_area(self):
        pass


# Коло
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def calculate_area(self):
        return math.pi * self.radius ** 2

    def draw(self):
        print(f"Малюємо коло з радіусом {self.radius}")


# Квадрат
class Square(Shape):
    def __init__(self, side):
        self.side = side

    def calculate_area(self):
        return self.side ** 2

    def draw(self):
        print(f"Малюємо квадрат зі стороною {self.side}")


# Трикутник
class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def calculate_area(self):
        return 0.5 * self.base * self.height

    def draw(self):
        print(f"Малюємо трикутник з основою {self.base} та висотою {self.height}")


# Поліморфізм
shapes = [
    Circle(5),
    Square(4),
    Triangle(6, 3)
]

for shape in shapes:
    shape.draw()
    print(f"Площа: {shape.calculate_area():.2f}")
    print("-" * 30)
