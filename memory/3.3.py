# a = 1
# b = 5
# ans = [x**2 for x in range(int(a), int(b) + 1)]


# a = 1
# b = 5
# [x**2 for x in range(a, b + (a < b) * 2 - 1, (a < b) * 2 - 1)]


# a = -9
# b = 15
# d = 3
# ans = [x for x in range(a, b + 1) if x % d == 0]
# print(ans)


# numbers = [1, 2, 3, 2, 1, 2, 3, 2, 1, 2]
# ans = {x for x in numbers if x % 2 != 0}
# print(ans)

# numbers = [number for number in range(16, 100, 4)]
# ans = {x for x in numbers if int(x**0.5) ** 2 == x}
# print(ans)


# sentence = "Ехали медведи на велосипеде"
# ans = [len(x) for x in sentence.split()]
# print(ans)

# text = (
#     "33 коровы,\n"
#     + "33 коровы,\n"
#     + "33 коровы -\n"
#     + "Свежая строка.\n"
#     + "33 коровы,\n"
#     + "Стих родился новый,\n"
#     + "Как стакан парного молока.\n"
#     + "Стих родился новый,\n"
#     + "Как стакан парного молока.\n"
# )
# ans = "".join(x for x in text if x.isdecimal())
# print(ans)


# string = "открытое акционерное общество"
# ans = "".join(x[0].upper() for x in string.split())
# print(ans)


# numbers = [1, 1, 3, 1, 10, 2, 4, 6, 7, 1, 2, 7]
# ans = " - ".join(str(x) for x in sorted(list(set(numbers))))
# print(ans)


# words = "My homework is too difficult!"
# ans = [
#     s
#     for s in words.split()
#     if sum([s.lower().count(x) for x in "аяуюоёэеиыaeiouy"]) >= 3
# ]
# print(ans)


# numbers = [-8, 7, -3, -2, 5, 0, 7, -2, -8, 6, -10, 4, -9, -9, 7]

# ans = {x for x in numbers if numbers.count(x) == 1}
# print(ans)


# numbers = {2, 4, 5, 7, -10, -8, 10, -9, -1}

# ans = max(x * y for x in numbers for y in numbers if x != y)
# print(ans)


# data = data = {"a": [1, 2, 3], "b": [2, 3, 4, 5]}

# ans = min(
#     x for x, arr in data.items() if min(sum(arr) for x, arr in data.items()) == sum(arr)
# )
# print(ans)


# data = {"a": [1, 2, 3], "b": [5, 2, 5], "c": [7, 15, 3]}

# ans = {x for x, arr in data.items() if sum(arr.count(x) for x in arr) != len(arr)}
# print(ans)


# text = """Ехали медведи
# На велосипеде.

# А за ними кот
# Задом наперёд."""
# ans = {symb: text.lower().count(symb) for symb in text.lower() if symb.isalpha()}
# print(ans)

# rle = [("1", 1), ("0", 2), ("5", 1), ("0", 2)]
# ans = "".join(symb * c for symb, c in rle)
# print(ans)


# n = 4
# ans = [[i * j for j in range(1, n + 1)] for i in range(1, n + 1)]
# print(ans)

# numbers = {1, 2, 3, 4, 5}
# ans = {x: [d for d in range(1, x + 1) if x % d == 0] for x in numbers}
# print(ans)


# numbers = set(range(11, 50, 2))
# ans = {x for x in numbers if len([d for d in range(1, x + 1) if x % d == 0]) == 2}
# print(ans)

text = "а за ними кот задом наперед"
ans = {
    tuple(sorted((word1, word2)))
    for word1 in text.split()
    for word2 in text.split()
    if len({x for x in word1} & {y for y in word2}) >= 3 and word2 != word1
}
print(ans)
