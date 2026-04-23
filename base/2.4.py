# n = int(input())

# for i in range(1, n + 1):
#     for j in range(1, n + 1):
#         print(i * j, end=" ")
#     print()


# n = int(input())

# for i in range(1, n + 1):
#     for j in range(1, n + 1):
#         print(f"{j} * {i} = {i*j}")


# n = int(input())
# curr = 0
# next = 1
# for i in range(1, n + 1):
#     print(i, end=" ")
#     curr += 1
#     if curr == next:
#         curr = 0
#         next += 1
#         print()

# n = int(input())
# sum = 0

# for _ in range(n):
#     x = int(input())

#     s = 0
#     while x > 0:
#         s += x % 10
#         x //= 10

#     sum += s

# print(sum)


# n = int(input())
# ans = 0

# for _ in range(n):
#     c = 0
#     while (s := input()) != "ВСЁ":
#         c += "зайка" in s
#     ans += c > 0

# print(ans)


# n = int(input())

# for i in range(n):
#     x = int(input())
#     if i == 0:
#         gcd = x
#         continue

#     gcd, x = min(gcd, x), max(gcd, x)
#     while x != 0:
#         gcd, x = x, gcd % x

# print(gcd)


# n = int(input())

# for i in range(1, n + 1):
#     for j in range(3 + i - 1, 0, -1):
#         print(f"До старта {j} секунд(ы)")
#     print(f"Старт {i}!!!")


# n = int(input())
# mx = -10000000
# mx_name = ""
# for i in range(n):
#     name = input()
#     x = int(input())

#     s = 0
#     while x > 0:
#         s += x % 10
#         x //= 10

#     if s >= mx:
#         mx = s
#         mx_name = name

# print(mx_name)


# n = int(input())
# ans = ""
# for i in range(n):
#     x = int(input())

#     mx = -1
#     while x > 0:
#         mx = max(mx, x % 10)
#         x //= 10

#     ans += str(mx)

# print(ans)


# n = int(input())
# print("А Б В")
# for i in range(1, n - 1):
#     for j in range(1, n - 1):
#         for k in range(1, n - 1):
#             if i + j + k == n:
#                 print(i, j, k)

# n = int(input())
# c = 0

# for _ in range(n):
#     x = int(input())

#     if x == 1:
#         continue

#     flag = True
#     for i in range(2, int(x**0.5) + 1):
#         if x % i == 0:
#             flag = False
#             break

#     c += flag

# print(c)


# n = int(input())
# m = int(input())
# k = len(str(n * m))
# start = 1
# for i in range(1, n + 1):
#     for j in range(start, start + m):
#         print(f"{j:{k}}", end=" ")
#     start += m
#     print()


# n = int(input())
# m = int(input())
# k = len(str(n * m))
# start = 1
# for i in range(1, n + 1):
#     for j in range(i, i + n * (m - 1) + 1, n):
#         print(f"{j:{k}}", end=" ")
#     # start += m
#     print()


# n = int(input())
# m = int(input())
# k = len(str(n * m))
# start = 1
# for i in range(1, n + 1):
#     if i % 2 != 0:
#         for j in range(start, start + m):
#             print(f"{j:{k}}", end=" ")
#     else:
#         for j in range(start + m - 1, start - 1, -1):
#             print(f"{j:{k}}", end=" ")
#     start += m
#     print()


# n = int(input())
# m = int(input())
# k = len(str(n * m))
# for i in range(1, n + 1):
#     for j in range(1, m + 1):
#         if j % 2 == 0:
#             print(f"{j*n-i+1:{k}}", end=" ")
#         else:
#             print(f"{(j-1)*n+i:{k}}", end=" ")
#     print()

# n = int(input())
# m = int(input())

# for i in range(1, n + 1):
#     for j in range(1, n + 1):
#         print(f"{j*i:^{m}}", end="")
#         if j != n:
#             print(f"|", end="")
#     print()
#     if i != n:
#         print("-" * (m * n + n - 1))


# n = int(input())
# c = 0
# for _ in range(n):
#     s = input()

#     c += s == s[::-1]

# print(c)


# n = int(input())
# curr = 0
# next = 1
# s = ""
# mx_len = -1
# for i in range(1, n + 1):
#     s += str(i)
#     curr += 1
#     if curr == next or i == n:
#         curr = 0
#         next += 1
#         mx_len = max(mx_len, len(s))
#         s = ""
#     else:
#         s += " "

# curr = 0
# next = 1
# s = ""
# for i in range(1, n + 1):
#     s += str(i)
#     curr += 1
#     if curr == next or i == n:
#         curr = 0
#         next += 1
#         print(f"{s:^{mx_len}}")
#         s = ""
#     else:
#         s += " "


# n = int(input())
# m = len(str(n - n // 2))
# for i in range(1, n + 1):
#     for j in range(1, n + 1):
#         a = min(i, n + 1 - i)
#         b = min(j, n + 1 - j)
#         print(f"{min(a, b):>{m}}", end=" ")
#     print()


n = int(input())
mx = -1
mx_p = 2

for p in range(2, 11):
    x = n
    s = 0
    while x > 0:
        s += x % p
        x //= p
    if s > mx:
        mx = s
        mx_p = p

print(mx_p)
