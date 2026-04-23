# while (s := input()) != "Три!":
#     print("Режим ожидания...")

# print("Ёлочка, гори!")

# ans = 0
# while (s := input()) != "Приехали!":
#     ans += "зайка" in s

# print(ans)

# a = int(input())
# b = int(input())
# for i in range(a, b + 1):
#     print(i, end=" ")


# a = int(input())
# b = int(input())

# if a < b:
#     for i in range(a, b + 1):
#         print(i, end=" ")
# else:
#     for i in range(a, b - 1, -1):
#         print(i, end=" ")

# sum = 0.0

# while (x := float(input())) != 0:
#     if x >= 500:
#         sum += 0.9 * x
#     else:
#         sum += x
# print(sum)


# a = int(input())
# b = int(input())

# while b != 0:
#     a, b = b, a % b
# print(a)


# a = int(input())
# b = int(input())
# c = a * b
# while b != 0:
#     a, b = b, a % b
# print(c // a)


# s = input()
# a = int(input())

# for _ in range(a):
#     print(s)


# a = int(input())
# ans = 1

# for i in range(1, a + 1):
#     ans *= i

# print(ans)

# x = 0
# y = 0

# while (s := input()) != "СТОП":
#     a = int(input())
#     match s:
#         case "СЕВЕР":
#             x += a
#         case "ЮГ":
#             x -= a
#         case "ВОСТОК":
#             y += a
#         case "ЗАПАД":
#             y -= a

# print(x)
# print(y)


# x = int(input())
# sum = 0

# while x > 0:
#     sum += x % 10
#     x //= 10
# print(sum)


# x = int(input())
# mx = -1

# while x > 0:
#     mx = max(mx, x % 10)
#     x //= 10

# print(mx)

# n = int(input())
# mi = "ЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯЯ"
# for _ in range(n):
#     s = input()
#     mi = min(mi, s)

# print(mi)


# x = int(input())

# if x == 1:
#     print("NO")
#     exit(0)

# for i in range(2, int(x**0.5) + 1):
#     if x % i == 0:
#         print("NO")
#         exit(0)

# print("YES")


# n = int(input())
# ans = 0
# for _ in range(n):
#     s = input()
#     ans += "зайка" in s

# print(ans)

# s = input()

# if s == s[::-1]:
#     print("YES")
# else:
#     print("NO")


# x = int(input())
# s = ""
# while x > 0:
#     if x % 10 % 2 != 0:
#         s = str(x % 10) + s
#     x //= 10
# print(s)


# x = int(input())

# for i in range(2, int(x**0.5) + 1):
#     while x % i == 0:
#         x //= i
#         if x > 1:
#             print(f"{i} * ", end="")
#         else:
#             print(f"{i}", end="")

# if x > 1:
#     print(x)


# left = 1
# right = 1000
# while left <= right:
#     m = (left + right) // 2
#     print(m)
#     s = input()
#     if s == "Меньше":
#         right = m - 1
#     elif s == "Больше":
#         left = m + 1
#     else:
#         break

# n = int(input())
# prev = 0
# for i in range(n):
#     b = int(input())
#     temp = b
#     h = b % 256
#     b -= h
#     b //= 256
#     r = b % 256
#     b -= r
#     b //= 256
#     m = b
#     if h != 37 * (m + r + prev) % 256:
#         print(i)
#         exit(0)
#     prev = temp
# print(-1)
