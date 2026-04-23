# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y


# point = Point(2, -7)
# print(point.x, point.y)


# class Point:
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y

#     def move(self, x, y):
#         self.x += x
#         self.y += y

#     def length(self, point):
#         L = ((self.x - point.x) ** 2 + (self.y - point.y) ** 2) ** 0.5

#         return round(L, 2)


# first_point = Point(2, -7)
# second_point = Point(7, 9)
# print(first_point.length(second_point))
# print(second_point.length(first_point))


# class RedButton:
#     def __init__(self):
#         self.counter = 0

#     def click(self):
#         print("Тревога!")
#         self.counter += 1

#     def count(self):
#         return self.counter


# first_button = RedButton()


# second_button = RedButton()
# for time in range(5):
#     if time % 2 == 0:
#         second_button.click()
#     else:
#         first_button.click()
# print(first_button.count(), second_button.count())


# class Programmer:
#     positions = {
#         "Junior": 10,
#         "Middle": 15,
#         "Senior": 20,
#     }

#     def __init__(self, name, position):
#         self.name = name
#         self.position = position
#         self.salary = self.positions[position]
#         self.money = 0
#         self.hours = 0

#     def work(self, time):
#         self.money += time * self.salary
#         self.hours += time

#     def rise(self):
#         if self.position == "Senior":
#             self.salary += 1
#         elif self.position == "Middle":
#             self.salary += 5
#             self.position = "Senior"
#         else:
#             self.salary += 5
#             self.position = "Middle"

#     def info(self):
#         return f"{self.name} {self.hours}ч. {self.money}тгр."


# programmer = Programmer("Васильев Иван", "Junior")
# programmer.work(750)
# print(programmer.info())
# programmer.rise()
# programmer.work(500)
# print(programmer.info())
# programmer.rise()
# programmer.work(250)
# print(programmer.info())
# programmer.rise()
# programmer.work(250)
# print(programmer.info())


# class Rectangle:
#     def __init__(self, point1, point2):
#         self.x1 = point1[0]
#         self.y1 = point1[1]
#         self.x2 = point2[0]
#         self.y2 = point2[1]
#         self.width = abs(self.x1 - self.x2)
#         self.height = abs(self.y1 - self.y2)

#     def perimeter(self):
#         P = 2 * (self.width + self.height)
#         return round(P, 2)

#     def area(self):
#         S = self.width * self.height
#         return round(S, 2)


# rect = Rectangle((3.2, -4.3), (7.52, 3.14))
# print(rect.perimeter())

# rect = Rectangle((7.52, -4.3), (3.2, 3.14))
# print(rect.area())


# class Rectangle:
#     def __init__(self, point1, point2):
#         self.x1 = point1[0]
#         self.y1 = point1[1]
#         self.x2 = point2[0]
#         self.y2 = point2[1]
#         self.lx = min(self.x1, self.x2)
#         self.ly = max(self.y1, self.y2)
#         self.width = abs(self.x1 - self.x2)
#         self.height = abs(self.y1 - self.y2)

#     def perimeter(self):
#         P = 2 * (self.width + self.height)
#         return round(P, 2)

#     def area(self):
#         S = self.width * self.height
#         return round(S, 2)

#     def get_pos(self):
#         return round(self.lx, 2), round(self.ly, 2)

#     def get_size(self):
#         return round(self.width, 2), round(self.height, 2)

#     def move(self, dx, dy):
#         self.lx += dx
#         self.ly += dy

#     def resize(self, width, height):
#         self.width = width
#         self.height = height


# rect = Rectangle((3.2, -4.3), (7.52, 3.14))
# print(rect.get_pos(), rect.get_size())
# rect.move(1.32, -5)
# print(rect.get_pos(), rect.get_size())

# rect = Rectangle((7.52, -4.3), (3.2, 3.14))
# print(rect.get_pos(), rect.get_size())
# rect.resize(23.5, 11.3)
# print(rect.get_pos(), rect.get_size())


class Rectangle:
    def __init__(self, point1, point2):
        self.x1 = point1[0]
        self.y1 = point1[1]
        self.x2 = point2[0]
        self.y2 = point2[1]
        self.lx = min(self.x1, self.x2)
        self.ly = max(self.y1, self.y2)
        self.width = abs(self.x1 - self.x2)
        self.height = abs(self.y1 - self.y2)

    def perimeter(self):
        P = 2 * (self.width + self.height)
        return round(P, 2)

    def area(self):
        S = self.width * self.height
        return round(S, 2)

    def get_pos(self):
        return round(self.lx, 2), round(self.ly, 2)

    def get_size(self):
        return round(self.width, 2), round(self.height, 2)

    def move(self, dx, dy):
        self.lx += dx
        self.ly += dy

    def resize(self, width, height):
        self.width = width
        self.height = height

    def turn(self):
        pass

    def scale(self, factor):
        self.width *= factor
        self.height *= factor
        self.lx *= factor
        self.ly *= factor


rect = Rectangle((3.14, 2.71), (-3.14, -2.71))
print(rect.get_pos(), rect.get_size(), sep="\n")
rect.scale(2.0)
print(rect.get_pos(), rect.get_size(), sep="\n")
