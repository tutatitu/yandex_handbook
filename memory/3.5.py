# from sys import stdin

# lines = [line.rstrip("\n") for line in stdin]

# summ = [sum(map(int, line.split())) for line in lines]
# ans = sum(summ)
# # ans = 0
# # for line in lines:
# #     s = map(int, line.split())
# #     ans += sum(s)

# print(ans)

# from sys import stdin

# lines = [line.rstrip("\n") for line in stdin]
# summ = 0
# for line in lines:
#     name, old, new = line.split()
#     old, new = map(int, [old, new])
#     summ += new - old

# ans = round(summ / len(lines))
# print(ans)


# from sys import stdin

# lines = [line.rstrip("\n") for line in stdin]


# for line in lines:
#     pos = len(line)
#     if line.find("#") > -1:
#         pos = line.find("#")
#     if pos == 0:
#         continue
#     print(line[:pos])

# while (s := input()) != "":
#     pos = len(s)
#     if s.find("#") > -1:
#         pos = s.find("#")
#     if pos == 0:
#         continue
#     print(s[:pos])


# from sys import stdin

# lines = [line.rstrip("\n") for line in stdin]
# word = lines.pop().lower()

# for line in lines:
#     if word not in line.lower():
#         continue
#     print(line)


# from sys import stdin

# lines = [line.rstrip("\n") for line in stdin]
# ans = set()
# for line in lines:
#     for word in line.split():
#         copy = word.lower()
#         if copy == copy[::-1]:
#             ans.add(word)
# ans = {
#     word
#     for line in lines
#     for word in line.split()
#     if word.lower() == word.lower()[::-1]
# }

# ans = list(ans)
# ans.sort()

# print("\n".join(ans))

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

# with open("cyrillic.txt", encoding="UTF-8") as file_in, open(
#     "transliteration.txt", "w", encoding="UTF-8"
# ) as file_out:
#     s = file_in.read()
#     for x in s:
#         temp = x.upper()
#         if temp in "ЬЪ":
#             continue
#         if temp not in translit:
#             print(x, end="", file=file_out)
#             continue
#         y = translit[temp]
#         if x.islower():
#             y = y.lower()
#         else:
#             y = y.capitalize()

#         print(y, end="", file=file_out)

# file_name = input()
# with open(file_name, encoding="UTF-8") as file_in:
#     lines = file_in.readlines()

# c = 0
# c_pos = 0
# mi = 10000000000000
# mx = -100000000000000
# summ = 0
# for line in lines:
#     a = list(map(int, line.split()))
#     c += len(a)
#     c_pos += len([x for x in a if x > 0])
#     mi = min(mi, min(a))
#     mx = max(mx, max(a))
#     summ += sum(a)

# print(c)
# print(c_pos)
# print(mi)
# print(mx)
# print(summ)
# print(round(summ / c, 2))

# filename = input()
# with open(filename) as file:
#     numbers = [int(x) for x in file.read().split()]

# print(len(numbers))
# print(len([x for x in numbers if x > 0]))
# print(min(numbers))
# print(max(numbers))
# print(sum(numbers))
# print(round(sum(numbers) / len(numbers), 2))


# filename1 = input()
# with open(filename1, encoding="UTF-8") as file:
#     words1 = {x for x in file.read().split()}

# # print(words1)
# filename2 = input()
# with open(filename2, encoding="UTF-8") as file:
#     words2 = {x for x in file.read().split()}
# # print(words2)

# res = list(words1 ^ words2)
# res.sort()
# # print(res)
# filename3 = input()
# with open(filename3, "w", encoding="UTF-8") as file:
#     print("\n".join(res), file=file)


# filename1 = input()
# res = []
# with open(filename1, encoding="UTF-8") as file:
#     lines = file.readlines()

# for line in lines:
#     # line = line.strip()
#     line = line.replace("\t", "")
#     line = line.replace("	", "")
#     line = line.replace("\n", "")
#     line = line.split()
#     if line == []:
#         continue
#     line = " ".join(line)
#     res += [line]
# # print(words1)
# filename2 = input()
# with open(filename2, "w", encoding="UTF-8") as file:
#     print("\n".join(res), file=file)


# filename1 = input()
# n = int(input())
# res = []
# with open(filename1, encoding="UTF-8") as file:
#     lines = file.readlines()

# lines = lines[-n:]

# print("".join(lines))
# for line in lines:
#     print(line.rstrip("\n"))

# filename1 = input()
# n = int(input())
# res = []
# with open(filename1, encoding="UTF-8") as file:
#     lines = file.readlines()

# lines = lines[-n:]

# print("".join(lines))
# import json

# filename = input()
# with open(filename) as file:
#     numbers = [int(x) for x in file.read().split()]


# records = {
#     "count": len(numbers),
#     "positive_count": len([x for x in numbers if x > 0]),
#     "min": min(numbers),
#     "max": max(numbers),
#     "sum": sum(numbers),
#     "average": round(sum(numbers) / len(numbers), 2),
# }
# out_filename = input()
# with open(out_filename, "w", encoding="UTF-8") as file_out:
#     json.dump(records, file_out, ensure_ascii=False, indent=4)


# filename_in = input()
# with open(filename_in, encoding="UTF-8") as file:
#     lines = file.readlines()


# filename_even = input()
# filename_odd = input()
# filename_eq = input()
# with open(filename_even, "w", encoding="UTF-8") as f_even, open(
#     filename_odd, "w", encoding="UTF-8"
# ) as f_odd, open(filename_eq, "w", encoding="UTF-8") as f_eq:
#     for line in lines:
#         numbers = [int(x) for x in line.rstrip("\n").split()]
#         print(numbers)
#         for x in numbers:
#             c_even = len([s for s in str(x) if int(s) % 2 == 0])
#             c_odd = len([s for s in str(x) if int(s) % 2 != 0])
#             if c_even > c_odd:
#                 print(x, end=" ", file=f_even)
#             elif c_even < c_odd:
#                 print(x, end=" ", file=f_odd)
#             else:
#                 print(x, end=" ", file=f_eq)
#         print("", file=f_even)
#         print("", file=f_odd)
#         print("", file=f_eq)


# import json
# from pprint import pprint
# from sys import stdin

# filename = input()
# with open(filename, encoding="UTF-8") as file:
#     records = json.load(file)
# # pprint(records)
# for line in stdin:
#     key, temp, value = line.rstrip("\n").split()
#     records[key] = value
#     # print([key, value])
# # pprint(records)
# with open(filename, "w", encoding="UTF-8") as file_out:
#     json.dump(records, file_out, ensure_ascii=False, indent=4)


# import json
# from pprint import pprint
# from sys import stdin

# filename1 = input()
# with open(filename1, encoding="UTF-8") as file:
#     records1 = json.load(file)

# filename2 = input()
# with open(filename2, encoding="UTF-8") as file:
#     records2 = json.load(file)


# res = {}

# for i, obj in enumerate(records1):
#     name = obj["name"]
#     res[name] = {}
#     for key, value in obj.items():
#         if key == "name":
#             continue
#         res[name][key] = value
# print(res)

# for i, obj in enumerate(records2):
#     name = obj["name"]
#     for key, value in obj.items():
#         if key == "name":
#             continue
#         if key not in res[name]:
#             res[name][key] = value
#         else:
#             res[name][key] = max(res[name][key], value)
# print(res)

# with open(filename1, "w", encoding="UTF-8") as file_out:
#     json.dump(res, file_out, ensure_ascii=False, indent=4)


# import json
# from sys import stdin

# with open("scoring.json", encoding="UTF-8") as file:
#     records = json.load(file)

# answers = [x.strip() for x in stdin]

# score = 0
# idx = 0

# for i, obj in enumerate(records):
#     points = int(obj["points"])
#     tests = obj["tests"]
#     size = len(tests)
#     for test in tests:
#         if test["pattern"].strip() == answers[idx]:
#             score += points // size
#         idx += 1
# print(score)

# from sys import stdin

# request = input().strip()
# request = request.lower()
# request = "".join(request.split())

# flag = True
# for filename in stdin:
#     filename = filename.rstrip()
#     with open(filename, encoding="UTF-8") as file:
#         lines = file.read().strip()

#     s = "".join(lines.split())
#     s = s.lower()
#     if request in s:
#         print(filename)
#         flag = False

# if flag:
#     print("404. Not Found")


# with open("secret.txt", encoding="UTF-8") as file:
#     data = file.read().strip()

# ans = ""
# for x in data:
#     # if ord(x) < 128:
#     #     ans += x
#     #     continue
#     x_b = bin(ord(x))[2:]

#     ans += chr(int(x_b[-8:], 2))

# print(ans)

# from os import SEEK_END
# from math import ceil

# filename = input()
# with open(filename, encoding="UTF-8") as file:
#     file.seek(0, SEEK_END)
#     ans = file.tell()


# if ans < 1024:
#     measure = "Б"
# elif ans < 1024**2:
#     ans = ceil(ans / 1024)
#     measure = "КБ"
# elif ans < 1024**3:
#     ans = ceil(ans / 1024**2)
#     measure = "МБ"
# else:
#     ans = ceil(ans / 1024**3)
#     measure = "ГБ"

# print(f"{ans}{measure}")

# dx = int(input())
# with open("public.txt", encoding="UTF-8") as file:
#     data = file.read().strip()

# secret = ""

# for symb in data:
#     if symb.upper() not in "QWERTYUIOPASDFGHJKLZXCVBNM":
#         secret += symb
#         continue
#     print(
#         symb,
#         ord(symb),
#         ord(symb) + dx,
#         chr((ord(symb) + dx)),
#         chr((ord(symb) + dx) % ord("A") % 26 + ord("A")),
#         chr((ord(symb) + dx) % ord("a") % 26 + ord("a")),
#     )
#     if symb == symb.lower():
#         secret += chr((ord(symb) + dx % 26 + ord("a")) % ord("a") % 26 + ord("a"))
#     else:
#         secret += chr((ord(symb) + dx % 26 + ord("A")) % ord("A") % 26 + ord("A"))

# with open("private.txt", "w", encoding="UTF-8") as file:
#     print(secret, file=file)

# from os import SEEK_END

# with open("sample02.num", mode="rb") as file:
#     data = file.read()
#     file.seek(0, SEEK_END)
#     le = file.tell()

# print([data], le)
# ans = 0
# for i in range(0, le, 2):
#     print(i, data[i], data[i + 1])
#     ans += int(data[i]) * 256 + int(data[i + 1])
# print(ans)


# from os import SEEK_END

# with open("sample02.num", mode="br") as file:
#     data = file.read().strip()
#     file.seek(0, SEEK_END)
#     le = file.tell()
# ans = 0
# for i in range(0, le, 2):
#     ans += int(data[i]) * 256 + int(data[i + 1])

# print(ans)


# with open("numbers.num", mode="rb") as file:
#     data = file.read()

# ans = 0
# for i in range(0, len(data), 2):
#     ans += data[i] * 16**2 + data[i + 1]

# print(ans % 65536)
