"""""" """
n = int(input())
m = int(input())
t = int(input())

hour = (m + t) // 60
n += hour
n %= 24
minute = (m + t) % 60

print(f"{n:02}:{minute:02}")
""" """"""
""" """ """
a = int(input())
b = int(input())
c = int(input())

print(f"{(abs(b-a)/ c):,.2f}")
""" """"""
""" """ """
sum = int(input())
s = input()
last = int(s, 2)

print(sum + last)
""" """"""

# s = input()
# cost = int(s, 2)
# money = int(input())
# print(money - cost)


# name = input()
# price = int(input())
# weight = int(input())
# money = int(input())
# final_cost = price * weight
# change = money - final_cost
# s = f"{weight}кг * {price}руб/кг"
# print("================Чек================")
# print(f"Товар: {name:>28}")
# print(f"Цена: {s:>29}")
# print(f"Итого: {final_cost:25}руб")
# print(f"Внесено: {money:23}руб")
# print(f"Сдача: {change:25}руб")
# print("===================================")

# n = int(input())
# m = int(input())
# k1 = int(input())
# k2 = int(input())

# x = (m - k2) * n // (k1 - k2)
# y = n - x
# print(x, y)
