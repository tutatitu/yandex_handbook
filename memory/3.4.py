# s = input().split()
# for i, x in enumerate(s, 1):
#     print(f"{i}. {x}")

# s1 = input().split(", ")
# s2 = input().split(", ")
# for x, y in zip(s1, s2):
#     print(f"{x} - {y}")

# from itertools import count

# start, finish, step = map(float, input().split())

# for x in count(start, step):
#     if x > finish:
#         break
#     print(f"{x:.2f}")

# from itertools import accumulate

# s = input().split()
# for i, x in enumerate(s):
#     s[i] = x + " "

# for value in accumulate(s):
#     print(value)

# from itertools import chain

# s1 = input().split(", ")
# s2 = input().split(", ")
# s3 = input().split(", ")

# a = list(chain(s1 + s2 + s3))
# a.sort()

# for i, x in enumerate(a, 1):
#     print(f"{i}. {x}")

# from itertools import product

# num = [
#     2,
#     3,
#     4,
#     5,
#     6,
#     7,
#     8,
#     9,
#     10,
#     "валет",
#     "дама",
#     "король",
#     "туз",
# ]

# mast = ["пик", "треф", "бубен", "червей"]

# s = input()

# mast.remove(s)

# for x, y in product(num, mast):
#     print(x, y)


# from itertools import combinations

# n = int(input())

# a = [input() for _ in range(n)]

# for x, y in combinations(a, 2):
#     print(f"{x} - {y}")

# from itertools import cycle

# n = int(input())

# a = [input() for _ in range(n)]

# m = int(input())
# c = 0
# for x in cycle(a):
#     if c == m:
#         break
#     c += 1
#     print(x)

# from itertools import product

# n = int(input())

# a = [x for x in range(1, n + 1)]

# for x, y in product(a, a):
#     print(x * y, end=" ")
#     if y == n:
#         print()

# from itertools import product

# n = int(input())

# print("А Б В")

# a = product(range(1, n + 1), repeat=3)

# for x, y, z in a:
#     if x + y + z == n:
#         print(x, y, z)


# n = int(input())
# m = int(input())

# linear = [x for x in range(1, n * m + 1)]
# chunk_size = m
# iters = [iter(linear)] * chunk_size
# result = list(zip(*iters))
# l = len(str(n * m))
# for s in result:
#     for x in s:
#         print(f"{x:{l}} ", end="")
#     print()


# linear = [1, 2, 3, 4, 5, 6]
# chunk_size = 3
# iters = [iter(linear)] * chunk_size
# result = list(zip(*iters))
# print(result)  # [(1, 2), (3, 4), (5, 6)]

# from itertools import chain

# n = int(input())
# a = []
# for _ in range(n):
#     s1 = input().split(", ")
#     a = chain(s1, a)
# a = list(a)
# a.sort()

# for i, x in enumerate(a, 1):
#     print(f"{i}. {x}")

# from itertools import permutations

# n = int(input())
# names = [input() for _ in range(n)]


# values = list(permutations(names))
# values.sort()

# for s in values:
#     print(", ".join(s))


# from itertools import permutations

# n = int(input())
# names = [input() for _ in range(n)]


# values = list(permutations(names, 3))
# values.sort()

# for s in values:
#     print(", ".join(s))


# from itertools import permutations, chain

# n = int(input())

# names = []
# for _ in range(n):
#     s = input().split(", ")
#     names = chain(names, s)

# names = list(names)

# values = list(permutations(names, 3))
# values.sort()

# for s in values:
#     print(" ".join(s))


# from itertools import product, combinations

# num = [
#     "2",
#     "3",
#     "4",
#     "5",
#     "6",
#     "7",
#     "8",
#     "9",
#     "10",
#     "валет",
#     "дама",
#     "король",
#     "туз",
# ]

# mast = ["пик", "треф", "бубен", "червей"]

# d = {"буби": "бубен", "пики": "пик", "трефы": "треф", "черви": "червей"}

# s = input()
# m = d[s]
# n = input()

# num.remove(n)

# num.sort()
# mast.sort()

# comb = product(num, mast)
# values = list(combinations(comb, 3))

# c = 0
# for x, y, z in values:
#     if ((m in x) + (m in y) + (m in z)) == 0:
#         continue
#     s = x + y + z
#     s1 = " ".join(x)
#     s2 = " ".join(y)
#     s3 = " ".join(z)
#     print(", ".join([s1, s2, s3]))
#     c += 1
#     if c == 10:
#         break


# from itertools import product, combinations

# num = [
#     "2",
#     "3",
#     "4",
#     "5",
#     "6",
#     "7",
#     "8",
#     "9",
#     "10",
#     "валет",
#     "дама",
#     "король",
#     "туз",
# ]

# mast = ["пик", "треф", "бубен", "червей"]

# d = {"буби": "бубен", "пики": "пик", "трефы": "треф", "черви": "червей"}

# s = input()
# m = d[s]
# n = input()

# pred = input()

# num.remove(n)

# num.sort()
# mast.sort()

# comb = product(num, mast)
# values = list(combinations(comb, 3))

# flag = False
# for x, y, z in values:
#     if ((m in x) + (m in y) + (m in z)) == 0:
#         continue
#     s = x + y + z
#     s1 = " ".join(x)
#     s2 = " ".join(y)
#     s3 = " ".join(z)
#     res = ", ".join([s1, s2, s3])
#     if flag:
#         print(res)
#         break

#     if res == pred:
#         flag = True

# from itertools import product

# s = input()

# values = list(product([0, 1], repeat=3))

# print("a b c f")
# for x in values:
#     a, b, c = x
#     f = eval(s)
#     print(a, b, c, int(f))

# s = "not a or b and c"
# a = 1
# b = 1
# c = 0
# f = eval(s)
# print(a, b, c, f)


# from itertools import product

# s = input()

# p = list({x for x in s if "A" <= x <= "Z"})
# p.sort()
# values = list(product([0, 1], repeat=len(p)))

# print(" ".join(p), "F")

# for x in values:
#     d = dict(zip(p, x))
#     f = eval(s, d)
#     print(*x, int(f))


# from itertools import product

# s = input()
# s = s.replace("->", "<=")
# s = s.replace("~", "==")

# print(s)
# p = list({x for x in s if "A" <= x <= "Z"})
# p.sort()
# values = list(product([0, 1], repeat=len(p)))

# print(" ".join(p), "F")

# for x in values:
#     d = dict(zip(p, x))
#     f = eval(s, d)
#     print(*x, int(f))


import re

expr = input()

tokens = re.findall(r"->|~|\^|not|and|or|\(|\)|[A-Z]", expr)

prec = {"not": 4, "and": 3, "or": 2, "^": 2, "~": 1, "->": 1}

out, stack = [], []
for t in tokens:
    if t.isupper():
        out.append(t)
    elif t == "(":
        stack.append(t)
    elif t == ")":
        while stack and stack[-1] != "(":
            out.append(stack.pop())
        stack.pop()
    else:  # Оператор
        while stack and stack[-1] != "(" and prec.get(stack[-1], 0) >= prec[t]:
            out.append(stack.pop())
        stack.append(t)
while stack:
    out.append(stack.pop())

variables = sorted(set(t for t in tokens if t.isupper()))
n = len(variables)


def calc(rpn, vals):
    st = []
    for t in rpn:
        if t.isupper():
            st.append(vals[t])
        elif t == "not":
            st.append(int(not st.pop()))
        else:
            b, a = st.pop(), st.pop()
            if t == "and":
                st.append(int(a and b))
            elif t == "or":
                st.append(int(a or b))
            elif t == "^":
                st.append(int(a ^ b))
            elif t == "~":
                st.append(int(a == b))
            elif t == "->":
                st.append(int((not a) or b))
    return st[0]


print(*variables, "F")
for i in range(1 << n):
    vals = {v: (i >> (n - 1 - j)) & 1 for j, v in enumerate(variables)}
    print(*(vals[v] for v in variables), calc(out, vals))
