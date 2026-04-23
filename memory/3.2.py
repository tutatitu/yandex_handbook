# s = set(input())
# for x in s:
#     print(x, end="")

# a = set(input())
# b = set(input())
# s = a & b
# for x in s:
#     print(x, end="")


# n = int(input())
# s = set()

# for _ in range(n):
#     a = input().split()
#     for x in a:
#         s.add(x)

# for x in s:
#     print(x)


# n = int(input())
# m = int(input())
# s_mann = set()
# s_ovs = set()
# for _ in range(n):
#     s_mann.add(input())

# for _ in range(m):
#     s_ovs.add(input())


# ans = s_mann & s_ovs

# if len(ans) == 0:
#     print("Таких нет")
# else:
#     print(len(ans))


# n = int(input())
# m = int(input())
# s = set()
# for _ in range(n + m):
#     s.add(input())

# ans = m + n - 2 * (m + n - len(s))

# if ans == 0:
#     print("Таких нет")
# else:
#     print(ans)


# n = int(input())
# m = int(input())
# s = []
# for _ in range(n + m):
#     x = input()
#     if x in s:
#         s.remove(x)
#     else:
#         s.append(x)
# s.sort()

# if len(s) == 0:
#     print("Таких нет")
# else:
#     for x in s:
#         print(x)
# morse = {
#     "A": ".-",
#     "B": "-...",
#     "C": "-.-.",
#     "D": "-..",
#     "E": ".",
#     "F": "..-.",
#     "G": "--.",
#     "H": "....",
#     "I": "..",
#     "J": ".---",
#     "K": "-.-",
#     "L": ".-..",
#     "M": "--",
#     "N": "-.",
#     "O": "---",
#     "P": ".--.",
#     "Q": "--.-",
#     "R": ".-.",
#     "S": "...",
#     "T": "-",
#     "U": "..-",
#     "V": "...-",
#     "W": ".--",
#     "X": "-..-",
#     "Y": "-.--",
#     "Z": "--..",
# }

# text = input().split()

# for word in text:
#     word = word.upper()
#     for x in word:
#         print(morse[x], end=" ")
#     print()


# n = int(input())
# d = dict()

# for _ in range(n):
#     s = input().split()
#     name, kashi = s[0], s[1:]
#     # d.get(kasha, []).append(name)
#     for kasha in kashi:
#         d[kasha] = d.get(kasha, []) + [name]

# kasha = input()

# if kasha not in d:
#     print("Таких нет")
#     exit(0)

# d[kasha].sort()

# for name in d[kasha]:
#     print(name)

# d = dict()
# while (s := input()) != "":
#     a = s.split()
#     for x in a:
#         d[x] = d.get(x, 0) + 1

# for name, c in d.items():
#     print(name, c)

# ans = []
# while (s := input()) != "":
#     a = s.split()
#     ans += [f'"{a[0]}": "{a[2]}",']

# for x in ans:
#     print(x)

# translit = {
#     "А": "A",
#     "Б": "B",
#     "В": "V",
#     "Г": "G",
#     "Д": "D",
#     "Е": "E",
#     "Ё": "E",
#     "Ж": "ZH",
#     "З": "Z",
#     "И": "I",
#     "Й": "I",
#     "К": "K",
#     "Л": "L",
#     "М": "M",
#     "Н": "N",
#     "О": "O",
#     "П": "P",
#     "Р": "R",
#     "С": "S",
#     "Т": "T",
#     "У": "U",
#     "Ф": "F",
#     "Х": "KH",
#     "Ц": "TC",
#     "Ч": "CH",
#     "Ш": "SH",
#     "Щ": "SHCH",
#     "Ы": "Y",
#     "Э": "E",
#     "Ю": "IU",
#     "Я": "IA",
# }

# s = input()

# for x in s:
#     temp = x.upper()
#     if temp in "ЬЪ":
#         continue
#     if temp not in translit:
#         print(x, end="")
#         continue

#     y = translit[temp]
#     if x.islower():
#         y = y.lower()
#     else:
#         y = y.capitalize()

#     print(y, end="")

# n = int(input())
# d = dict()
# a = []
# for _ in range(n):
#     s = input()
#     a += [s]
#     d[s] = d.get(s, 0) + 1

# ans = 0

# for x in a:
#     ans += d[x] > 1

# print(ans)


# n = int(input())
# d = dict()
# a = []
# for _ in range(n):
#     s = input()
#     d[s] = d.get(s, 0) + 1
#     if d[s] == 1:
#         a += [s]

# a.sort()
# flag = True

# for x in a:
#     if d[x] > 1:
#         flag = False
#         print(f"{x} - {d[x]}")
# if flag:
#     print("Однофамильцев нет")


# n = int(input())
# s = set()
# for _ in range(n):
#     x = input()
#     s.add(x)

# m = int(input())
# for _ in range(m):
#     c = int(input())
#     a = set()
#     for __ in range(c):
#         x = input()
#         a.add(x)
#     s = s - a

# if len(s) == 0:
#     print("Готовить нечего")
#     exit(0)

# a = list(s)
# a.sort()

# for x in a:
#     print(x)


# n = int(input())
# s = set()
# for _ in range(n):
#     s.add(input())

# d = dict()
# m = int(input())
# ans = []
# for _ in range(m):
#     name = input()
#     c = int(input())
#     a = set()
#     for __ in range(c):
#         a.add(input())
#     if a <= s:
#         ans += [name]

# if len(ans) == 0:
#     print("Готовить нечего")
#     exit(0)

# ans.sort()

# for x in ans:
#     print(x)

# a = map(int, input().split())
# ans = []
# for x in a:
#     s = bin(x)[2:]
#     d = dict()
#     d["digits"] = len(s)
#     d["units"] = s.count("1")
#     d["zeros"] = s.count("0")
#     ans += [d]
# print(ans)

# ans = set()
# while (s := input()) != "":
#     a = s.split()
#     n = len(a)
#     if n == 1:
#         continue
#     for i, x in enumerate(a):
#         if x == "зайка":
#             if i == 0:
#                 ans.add(a[i + 1])
#             elif i == n - 1:
#                 ans.add(a[i - 1])
#             else:
#                 ans.add(a[i - 1])
#                 ans.add(a[i + 1])
# for x in ans:
#     print(x)

# friends = dict()
# s = set()
# while (x := input()) != "":
#     a, b = x.split()
#     s.add(a)
#     s.add(b)
#     if a not in friends:
#         friends[a] = set()
#     friends[a].add(b)

#     if b not in friends:
#         friends[b] = set()
#     friends[b].add(a)

# names = list(s)
# names.sort()

# for name in names:
#     print(f"{name}: ", end="")
#     ans = set()
#     for friend_1 in friends[name]:
#         ans = ans | friends[friend_1]
#     ans = ans - {name}
#     ans = ans - friends[name]
#     res = list(ans)
#     res.sort()

#     if not res:
#         print()
#     else:
#         print(", ".join(res))


# n = int(input())
# d = dict()
# for _ in range(n):
#     x, y = map(int, input().split())
#     x //= 10
#     y //= 10
#     d[(x, y)] = d.get((x, y), 0) + 1

# print(max(d.values()))


# n = int(input())
# d = dict()
# for _ in range(n):
#     name, *foo = input().split()
#     name = name.rstrip(":")
#     temp = set()
#     for x in foo:
#         x = x.rstrip(",")
#         if x not in d:
#             d[x] = set()
#         d[x].add(name)

# ans = []

# for toy, names in d.items():
#     if len(names) == 1:
#         ans += [toy]
# ans.sort()

# for x in ans:
#     print(x)

s = set(map(int, input().split("; ")))

d = dict()


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


for x in s:
    for y in s:
        if x != y and gcd(x, y) == 1:
            if x not in d:
                d[x] = set()
            d[x].add(y)

            if y not in d:
                d[y] = set()
            d[y].add(x)

for x in s:
    if x not in d:
        continue
    ans = list(d[x])
    ans.sort()
    ans = map(str, ans)
    print(f"{x} - ", end="")
    print(", ".join(ans))
