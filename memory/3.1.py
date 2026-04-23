# n = int(input())
# c = 0

# for _ in range(n):
#     s = input()
#     c += s[0] in "абв"

# if c == n:
#     print("YES")
# else:
#     print("NO")


# s = input()

# for x in s:
#     print(x)

# L = int(input())
# n = int(input())

# for _ in range(n):
#     s = input()
#     if len(s) > L:
#         s = s[: L - 3]
#         s += "..."
#     print(s)

# while (s := input()) != "":
#     if s[:2] == "##":
#         s = s[2:]
#     if s[-3:] == "@@@":
#         continue
#     print(s)

# s = input()

# if s == s[::-1]:
#     print("YES")
# else:
#     print("NO")


# n = int(input())
# c = 0

# for _ in range(n):
#     s = input()
#     c += s.count("зайка")

# print(c)


# a, b = map(int, input().split())
# print(a + b)


# n = int(input())

# for _ in range(n):
#     c = 1
#     flag = True
#     s = input()
#     words = s.split()
#     for word in words:
#         if word != "зайка":
#             c += len(word) + 1
#         else:
#             flag = False
#             print(c)
#             break
#     if flag and c > 1:
#         print("Заек нет =(")


# while (s := input()) != "":
#     pos = len(s)
#     if s.find("#") > -1:
#         pos = s.find("#")
#     if pos == 0:
#         continue
#     print(s[:pos])

# c = [0] * 10000

# while (s := input()) != "ФИНИШ":
#     s = s.lower()
#     for x in s:
#         if x.isalpha() is False:
#             continue
#         c[ord(x)] += 1

# mx = max(c)
# for i, x in enumerate(c):
#     if x == mx:
#         print(chr(i))
#         break

# n = int(input())
# a = []

# for _ in range(n):
#     a.append(input())

# request = input().lower()

# for s in a:
#     if request in s.lower():
#         print(s)


# n = int(input())
# a = ["Манная", "Гречневая", "Пшённая", "Овсяная", "Рисовая"]

# if n >= 5:
#     a *= n // 5
#     a += a[: n % 5]
# else:
#     a = a[: n % 5]

# for x in a:
#     print(x)


# n = int(input())
# a = []

# for _ in range(n):
#     a.append(int(input()))

# power = int(input())

# for x in a:
#     print(x**power)


# a = list(map(int, input().split()))

# power = int(input())

# for x in a:
#     print(x**power, end=" ")

# a = list(map(int, input().split()))
# gcd = a[0]
# for x in a:
#     gcd, x = min(gcd, x), max(gcd, x)
#     while x != 0:
#         gcd, x = x, gcd % x

# print(gcd)


# L = int(input())
# N = int(input())
# a = []
# c = 0

# for _ in range(N):
#     s = input()
#     a.append(s)

# print(a)

# for s in a:
#     c += len(s)
#     print(c)
#     if c < L:
#         continue
#     if c <= L:
#         for x in a:
#             print(x)
#         exit(0)
#     if len(a[-1]) <= 3:
#         a.pop()
#         a[-1] += "..."
#     else:
#         a[-1] = a[-1][: L - c - 3] + "..."

# for x in a:
#     print(x)

# print(
#     len(
#         "Энтузиаст написал программу для управления громкостью с помощью жестов, чтоб не вставать с диванаБлагодаря ей он может регулировать громкость..."
#     )
# )


# L = int(input())
# N = int(input())
# lines = []
# total_len = 0

# for _ in range(N):
#     s = input()
#     lines.append(s)
#     total_len += len(s)

# if total_len <= L:
#     for x in lines:
#         print(x)
# else:
#     out = []
#     cur_len = 0
#     for s in lines:
#         if cur_len + len(s) <= L - 3:
#             out.append(s)
#             cur_len += len(s)
#         else:
#             free = L - 3 - cur_len
#             if free > 0:
#                 out.append(s[:free] + "...")
#             else:
#                 if out:
#                     out[-1] += "..."
#                 else:
#                     out.append("...")
#             break

#     for x in out:
#         print(x)


# a = input().split()
# s = ""
# for x in a:
#     s += x
# s = s.lower()
# if s == s[::-1]:
#     print("YES")
# else:
#     print("NO")

# s = input()
# symb = s[0]
# c = 0
# for i, x in enumerate(s):
#     if x != symb:
#         print(symb, c)
#         c = 1
#         symb = x
#     else:
#         c += 1
# print(symb, c)

# a = input().split()
# s = []
# for x in a:
#     if x not in "+-*":
#         s += [int(x)]
#     else:
#         b = s.pop()
#         a = s.pop()
#         res = 0
#         if x == "-":
#             res = a - b
#         elif x == "+":
#             res = a + b
#         else:
#             res = a * b
#         s += [res]

# print(s.pop())


a = input().split()
s = []


def fact(x):
    ans = 1
    for i in range(1, x + 1):
        ans *= i
    return ans


for x in a:
    if x in "+-*/":
        b = s.pop()
        a = s.pop()
        res = 0
        match x:
            case "-":
                res = a - b
            case "+":
                res = a + b
            case "/":
                res = a // b
            case "*":
                res = a * b
        s += [res]
    elif x in "!~#":
        a = s.pop()
        res = a
        match x:
            case "!":
                res = fact(a)
            case "~":
                res = -a
            case "#":
                s += [res]
        s += [res]
    elif x == "@":
        c = s.pop()
        b = s.pop()
        a = s.pop()
        s += [b, c, a]
    else:
        s += [int(x)]

print(s.pop())
