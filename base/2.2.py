# name = input("Как Вас зовут?\n")
# print(f"Здравствуйте, {name}!")
# dela = input("Как дела?\n")

# if dela == "хорошо":
#     print("Я за Вас рада!")
# else:
#     print("Всё наладится!")

# a = int(input())
# b = int(input())

# if a > b:
#     print("Петя")
# else:
#     print("Вася")


# a = int(input())
# b = int(input())
# c = int(input())
# if a > b and a > c:
#     print("Петя")
# elif b > a and b > c:
#     print("Вася")
# else:
#     print("Толя")


# a = int(input())
# name1 = "Петя"
# b = int(input())
# name2 = "Вася"
# c = int(input())
# name3 = "Толя"
# if a < b:
#     a, b = b, a
#     name1, name2 = name2, name1
# if a < c:
#     a, c = b, c
#     name1, name3 = name3, name1
# if b < c:
#     b, c = c, b
#     name2, name3 = name3, name2

# print(f"1. {name1}")
# print(f"2. {name2}")
# print(f"3. {name3}")


# n = int(input())
# m = int(input())

# if n + 6 > m + 12:
#     print("Петя")
# else:
#     print("Вася")


# n = int(input())
# if n % 400 == 0 or n % 4 == 0 and n % 100 != 0:
#     print("YES")
# else:
#     print("NO")

# n = int(input())

# if str(n) == str(n)[::-1]:
#     print("YES")
# else:
#     print("NO")


# s = input()

# if "зайка" in s:
#     print("YES")
# else:
#     print("NO")

# a = input()
# b = input()
# c = input()
# print(min(a, b, c))

# s = input()
# a = int(s[0]) + int(s[1])
# b = int(s[1]) + int(s[2])

# if a > b:
#     print(a, b, sep="")
# else:
#     print(b, a, sep="")


# n = int(input())
# a = n % 10
# b = n // 10 % 10
# c = n // 100
# mx = max(a, b, c)
# mi = min(a, b, c)
# avg = a + b + c - mx - mi
# if mi + mx == avg * 2:
#     print("YES")
# else:
#     print("NO")


# a = int(input())
# b = int(input())
# c = int(input())

# if a + b > c and a + c > b and b + c > a:
#     print("YES")
# else:
#     print("NO")


# a = int(input())
# b = int(input())
# c = int(input())

# f1, s1 = a // 10, a % 10
# f2, s2 = b // 10, b % 10
# f3, s3 = c // 10, c % 10

# if f1 == f2 == f3:
#     print(f1)
# else:
#     print(s1)


# n = int(input())
# a = n % 10
# b = n // 10 % 10
# c = n // 100
# mx = max(a, b, c)
# mi = min(a, b, c)
# avg = a + b + c - mx - mi

# if mi == 0:
#     print(f"{avg}{mi} {mx}{avg}")
# else:
#     print(f"{mi}{avg} {mx}{avg}")

# a = int(input())
# b = int(input())

# f1, s1 = a // 10, a % 10
# f2, s2 = b // 10, b % 10

# mx = max(f1, s1, f2, s2)
# mi = min(f1, s1, f2, s2)
# sum = (f1 + s1 + f2 + s2 - mx - mi) % 10

# print(f"{mx}{sum}{mi}")


# a = int(input())
# name1 = "Петя"
# b = int(input())
# name2 = "Вася"
# c = int(input())
# name3 = "Толя"
# if a < b:
#     a, b = b, a
#     name1, name2 = name2, name1
# if a < c:
#     a, c = b, c
#     name1, name3 = name3, name1
# if b < c:
#     b, c = c, b
#     name2, name3 = name3, name2

# print(f"{name1:^24}")
# print(f"  {name2:<24}")
# print(f"{name3:>22}")
# print("   II      I      III   ")

# a = float(input())
# b = float(input())
# c = float(input())
# D = b**2 - 4 * a * c
# if a == 0:
#     if b != 0:
#         print(f"{(-c+0)/b:.2f}")
#     elif c == 0:
#         print("Infinite solutions")
#     else:
#         print("No solution")
# elif D < 0:
#     print("No solution")
# elif D == 0:
#     print(f"{(-b+0)/(2*a):.2f}")
# else:
#     x1 = (-b - D**0.5) / (2 * a)
#     x2 = (-b + D**0.5) / (2 * a)
#     if x1 < x2:
#         print(f"{x1:.2f} {x2:.2f}")
#     else:
#         print(f"{x2:.2f} {x1:.2f}")

# a = int(input())
# b = int(input())
# c = int(input())

# mx = max(a, b, c)
# mi = min(a, b, c)
# avg = a + b + c - mx - mi

# cos = (mx**2 - avg**2 - mi**2) / (-2 * avg * mi) + 0

# if cos == 0:
#     print("100%")
# elif cos < 0:
#     print("велика")
# else:
#     print("крайне мала")


# x = float(input())
# y = float(input())

# if x**2 + y**2 > 100:
#     print("Вы вышли в море и рискуете быть съеденным акулой!")
# elif (
#     (x >= 0 and y >= 0 and x**2 + y**2 <= 25)
#     or (y <= 0 and y >= 1 / 4 * (x**2 + 2 * x - 35))
#     or (0 <= y <= 5 and -4 <= x <= 0)
#     or (y <= 5 / 3 * x + 35 / 3 and -7 <= x <= -4 and 0 <= y <= 5)
# ):
#     print("Опасность! Покиньте зону как можно скорее!")
# else:
#     print("Зона безопасна. Продолжайте работу.")


# a = input()
# b = input()
# c = input()

# if a > b:
#     a, b = b, a
# if a > c:
#     a, c = c, a
# if b > c:
#     b, c = c, b

# if "зайка" in a:
#     print(a, len(a))
# elif "зайка" in b:
#     print(b, len(b))
# else:
#     print(c, len(c))
