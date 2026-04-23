# def print_hello(name):
#     print(f"Hello, {name}!")


# string = "Yandex"
# print_hello(string)


# def gcd(a, b):
#     while b != 0:
#         a, b = b, a % b
#     return a


# result = gcd(144, 96)
# print(result)


# def number_length(x):
#     return len(str(abs(x)))


# result = number_length(-100500)
# print(result)


# def take_small(a):
#     return [x for x in a if x < 100]


# money = [1, 5, 200, 0.5, 0.05, 10, 25, 1000, 5000, 1, 2, 100, 0.1, 5, 2000, 0.01]
# result = take_small(money)
# print(result)


# def click():
#     global x
#     x += 1


# def get_count():
#     return x


# x = 0
# click()
# click()
# click()
# print(get_count())


# def move(name, x):
#     global __sum

#     if name == "Петя":
#         __sum += x
#     else:
#         __sum -= x


# def game_over():
#     if __sum > 0:
#         return "Петя"
#     if __sum < 0:
#         return "Ваня"

#     return "Ничья"


# __sum = 0
# move("Петя", 3)
# move("Ваня", 4)
# move("Петя", 4)
# move("Ваня", 3)
# print(game_over())


# def max2D(a):
#     return max(y for x in a for y in x)


# result = max2D([[-5, -43, 72, 89], [-40, 92, -1, -73], [30, -75, 23, 94]])
# print(result)


# def fragments(a):
#     res = []
#     temp = []
#     for i in range(len(a) - 1):
#         temp.append(a[i])
#         if a[i] > a[i + 1]:
#             res.append(temp)
#             temp = []
#     temp.append(a[i + 1])
#     res.append(temp)
#     return res


# result = fragments([-4, -2, 5, 0, 3, 7, -8, -2, 6, 7, 6, 8, 10, 5, 7, 8])
# print(result)

# MONTH = [
#     {},
#     {"ru": "Январь", "en": "January"},
#     {"ru": "Февраль", "en": "February"},
#     {"ru": "Март", "en": "March"},
#     {"ru": "Апрель", "en": "April"},
#     {"ru": "Май", "en": "May"},
#     {"ru": "Июнь", "en": "June"},
#     {"ru": "Июль", "en": "July"},
#     {"ru": "Август", "en": "August"},
#     {"ru": "Сентябрь", "en": "September"},
#     {"ru": "Октябрь", "en": "October"},
#     {"ru": "Ноябрь", "en": "November"},
#     {"ru": "Декабрь", "en": "December"},
# ]


# def month(n, lang):
#     return MONTH[n][lang]


# result = month(1, "en")
# print(result)


# def split_numbers(s):
#     return tuple(map(int, s.split()))


# result = split_numbers("1 -2 3 -4 5")
# print(result)


# def find_mountains(a):
#     res = []
#     for i in range(1, len(a) - 1):
#         if a[i - 1] < a[i] and a[i] > a[i + 1]:
#             res.append(i + 1)
#     return tuple(res)


# result = find_mountains([1, 2, 1, 4, 1])
# print(result)


# def find_mountains(a):
#     res = []
#     Dx = [-1, 0, 1]
#     Dy = [-1, 0, 1]
#     for i in range(1, len(a) - 1):
#         for j in range(1, len(a[i]) - 1):
#             c = 0
#             for dx in Dx:
#                 for dy in Dx:
#                     if a[i][j] > a[i + dx][j + dy]:
#                         c += 1
#             if c == 8:
#                 res.append((i + 1, j + 1))
#     return tuple(res)


# result = find_mountains(
#     [
#         [1, 1, 1, 1, 1, 1],
#         [1, 2, 1, 5, 4, 1],
#         [1, 1, 1, 3, 4, 3],
#         [2, 3, 3, 1, 2, 3],
#         [1, 2, 1, 3, 2, 1],
#     ]
# )
# print(result)

# printed = set()


# def modern_print(s):
#     global printed

#     if s not in printed:
#         printed.add(s)
#         print(s)


# modern_print("Ало!")
# modern_print("Ало!")
# modern_print("Я тебя не слышу")
# modern_print("Ало!")
# modern_print("Ало!")
# modern_print("Позвони когда сможешь")
# modern_print("Позвони когда сможешь")
# modern_print("Я тебя не слышу")


# def can_eat(c1, c2):
#     x1, y1 = c1
#     x2, y2 = c2

#     r1 = abs(x2 - x1)
#     r2 = abs(y2 - y1)

#     return r1 == 1 and r2 == 2 or r1 == 2 and r2 == 1


# result = can_eat((5, 5), (6, 6))
# print(result)


# def get_dict(s):
#     a = s.split(";")
#     res = dict()
#     for x in a:
#         key, value = x.split("=")
#         try:
#             if "." in value:
#                 processed_value = float(value)
#             else:
#                 processed_value = int(value)
#         except ValueError:
#             processed_value = value

#         res[key] = processed_value
#     return res


# result = get_dict("id=-00.006;ip=127.0.0.1;phone=+7-(123)-456-78-90")
# print(result)


# def is_palindrome(a):

#     if isinstance(a, list | str | tuple):
#         return a[::-1] == a
#     else:
#         return str(a)[::-1] == str(a)


# result = is_palindrome(-121)
# print(result)


# def is_prime(x):
#     if x == 1:
#         return False
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0:
#             return False
#     return True


# result = is_prime()
# print(result)


# def merge(a, b):
#     n, m = len(a), len(b)
#     res = []
#     L = 0
#     R = 0

#     while L < n and R < m:
#         if a[L] < b[R]:
#             res.append(a[L])
#             L += 1
#         else:
#             res.append(b[R])
#             R += 1
#     while L < n:
#         res.append(a[L])
#         L += 1
#     while R < m:
#         res.append(b[R])
#         R += 1

#     return tuple(res)


# result = merge((1, 2), (3, 4, 5))
# print(result)


# def swap(a, b):
#     copy_a = []
#     copy_b = []
#     copy_a = copy_a + a
#     copy_b = copy_b + b
#     del a[:]
#     a += copy_b
#     del b[:]
#     b += copy_a


# def swap(a, b):
#     a[:], b[:] = b[:], a[:]


# a = b = [1, 2]
# c = d = [2, 1]
# print(a, b, c, d)
# swap(a, c)
# print(a, b, c, d)


# ROMAN = [
#     (1000, "M"),
#     (900, "CM"),
#     (500, "D"),
#     (400, "CD"),
#     (100, "C"),
#     (90, "XC"),
#     (50, "L"),
#     (40, "XL"),
#     (10, "X"),
#     (9, "IX"),
#     (5, "V"),
#     (4, "IV"),
#     (1, "I"),
# ]


# def to_roman(n):
#     res = ""

#     i = 0
#     while n > 0:
#         x, y = ROMAN[i]
#         c = 0
#         while n >= x:
#             c += 1
#             n -= x
#         res += c * y
#         i += 1
#     return res


# def roman(a, b):
#     x = to_roman(a)
#     y = to_roman(b)
#     z = to_roman(a + b)

#     return f"{x} + {y} = {z}"


# result = roman(1499, 2500)
# print(result)
