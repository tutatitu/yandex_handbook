# def make_list(n, value=None):
#     if value is None:
#         value = 0

#     return [value for i in range(n)]


# result = make_list(5, 1)
# print(result)


# def make_matrix(size, value=None):
#     if value is None:
#         value = 0

#     if isinstance(size, tuple):
#         n, m = size
#     else:
#         n, m = size, size
#     return [[value for i in range(n)] for j in range(m)]


# result = make_matrix(3)
# print(result)


# def GCD(a, b):
#     while b != 0:
#         a, b = b, a % b
#     return a


# def gcd(*a):
#     res = a[0]
#     for x in a:
#         res = GCD(res, x)

#     return res


# result = gcd(3)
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


# def month(n, lang=None):
#     if lang is None:
#         lang = "ru"
#     return MONTH[n][lang]


# result = month(7)
# print(result)


# def to_string(*s, sep=" ", end="\n"):
#     return sep.join(map(str, s)) + end


# result = to_string(1, 2, 3)
# print([result])


# def get_operator(op):
#     match op:
#         case "+":
#             return lambda x, y: x + y
#         case "-":
#             return lambda x, y: x - y
#         case "*":
#             return lambda x, y: x * y
#         case "//":
#             return lambda x, y: x // y
#         case "**":
#             return lambda x, y: x**y


# operator_power = get_operator("**")
# print(operator_power(2, 10))


# def get_formatter(sep=" ", end="\n"):
#     return lambda *s: sep.join(map(str, s)) + end


# formatter = get_formatter(end="!", sep=", ")
# print(formatter("Hello", "world"))


# def grow(*data, **kwargs):
#     res = list(data)
#     for x, y in kwargs.items():
#         for i in range(len(data)):
#             if data[i] % len(x) == 0:
#                 res[i] += y
#     return tuple(res)


# result = grow(1, 2, 3, 4, 5, ab=7, dad=10)
# print(result)


# def product(*data, **kwargs):
#     ans = []
#     for s in data:
#         res = 1
#         flag = False
#         for x, y in kwargs.items():
#             if x in s:
#                 res *= y
#                 flag = True
#         if flag:
#             ans.append(res)

#     return tuple(ans)


# result = product("Ann", "Bob", "Chuck", a=9, n=5, u=3, c=2, A=5)
# print(result)


# def choice(*args, max=None, min=None):
#     if max is None:
#         return sorted([min(x) for x in args])[0]

#     return sorted([max(x) for x in args])[-1]


# def choice(*args, max=None, min=None):
#     if max is None:
#         return sorted(map(min, args))[0]

#     return sorted(map(max, args))[-1]


# def choice(*args, **kwargs):
#     name, f = kwargs.popitem()

#     g = min if name == "min" else max

#     return g(map(f, args))


# result = choice(1, 2, 3, 4, 5, max=lambda x: 2**x)
# print(result)


# COFFEE = {
#     "Эспрессо": (1, 0, 0),
#     "Капучино": (1, 3, 0),
#     "Макиато": (2, 1, 0),
#     "Кофе по-венски": (1, 0, 2),
#     "Латте Макиато": (1, 2, 1),
#     "Кон Панна": (1, 0, 1),
# }


# def order(*choice):
#     global in_stock
#     for coffee in choice:
#         x, y, z = COFFEE[coffee]

#         if in_stock["coffee"] >= x and in_stock["milk"] >= y and in_stock["cream"] >= z:
#             in_stock["coffee"] -= x
#             in_stock["milk"] -= y
#             in_stock["cream"] -= z
#             return coffee
#     return "К сожалению, не можем предложить Вам напиток"


# in_stock = {"coffee": 4, "milk": 4, "cream": 0}
# print(order("Капучино", "Макиато", "Эспрессо"))
# print(order("Капучино", "Макиато", "Эспрессо"))
# print(order("Капучино", "Макиато", "Эспрессо"))

# first, second = [], []


# def enter_results(*args):
#     global first, second

#     first += args[::2]
#     second += args[1::2]


# def get_sum():
#     sum1 = round(sum(first), 2)
#     sum2 = round(sum(second), 2)
#     return tuple([sum1, sum2])


# def get_average():
#     avg1 = round(sum(first) / len(first), 2) if len(first) else 0
#     avg2 = round(sum(second) / len(second), 2) if len(second) else 0
#     return tuple([avg1, avg2])


# enter_results(1, 2, 3, 4, 5, 6)
# print(get_sum(), get_average())
# enter_results(1, 2)
# print(get_sum(), get_average())


# string = "мама мыла раму"
# print(sorted(string.split(), key=lambda s: (len(s), s.lower())))


# print(*filter(lambda key: sum(map(int, str(key))) % 2 == 0, (32, 64, 128, 256, 512)))


# def get_repeater(*args):
#     f, count = args

#     def rep(x):
#         res = x
#         for _ in range(count):
#             res = f(res)
#         return res

#     return rep


# repeater = get_repeater(lambda x: x + 1, 5)
# print(repeater(2))


# def hello(username):
#     print(f"Здравствуйте, {username}!")


# def alert(username):
#     print(f"!!! Попытка взлома аккаунта {username} !!!")
#     print("Блокировка системы через...", 5, 4, 3, 2, 1, "ТРЕВОГА!", sep="\n")


# def login(*args):
#     name, password, ok, fail = args

#     summ = sum(map(ord, str(name)))
#     summ *= len(str(name))

#     alf = "0123456789ABCDEF"
#     s = ""
#     while summ > 0:
#         s += alf[summ % 16]
#         summ //= 16

#     if s == password:
#         ok(name)
#     else:
#         fail(name)


# login("оченьМаленькийРозовыйПони", "EDE5A", hello, alert)


# print(
#     dict(
#         filter(
#             lambda s: isinstance(s[1], list)
#             and len([x for x in s[1] if x % 2 == 0]) > 0,
#             {"first": 2, "second": "2 + 2 = 4", "third": [1, 2, 3]}.items(),
#         )
#     )
# )


# print(
#     dict(
#         filter(
#             lambda s: isinstance(s[1], list) and any(int(x) % 2 == 0 for x in s[1]),
#             {"first": [7, 2, "1"], "second": (45, 2, 14), "third": [98]}.items(),
#         )
#     )
# )

# lambda s: isinstance(s[1], list) and len([x for x in s[1] if int(x) % 2 == 0]) > 0

# lambda s: isinstance(s[1], list) and any(int(x) % 2 == 0 for x in s[1])


# print(
#     dict(
#         map(
#             lambda s: (
#                 "".join(filter(lambda x: x.isalpha(), s[0].lower())),
#                 sum(s[1]) if isinstance(s[1], tuple | list | set) else s[1],
#             ),
#             {"First1": 2, "second:": {2, 1, 1}, "THIRD  1": [1, 2, 3]}.items(),
#         )
#     )
# )

# lambda s: (
#     "".join(filter(lambda x: x.isalpha(), s[0].lower())),
#     sum(s[1]) if isinstance(s[1], (tuple, list, set)) else s[1],
# )


# def secret_replace(text, **kwargs):
#     d = dict()
#     res = ""
#     for symb in text:
#         if symb not in kwargs:
#             res += symb
#             continue

#         values = kwargs[symb]
#         idx = d.get(symb, 0)
#         res += values[idx % len(values)]
#         d[symb] = idx + 1

#     return res


# result = secret_replace(
#     "ABRA-KADABRA",
#     A=("Z", "1", "!"),
#     B=("3",),
#     R=("X", "7"),
#     K=("G", "H"),
#     D=("0", "2"),
# )
# print(result)

import datetime

db = []


def insert(*args):
    for line in args:
        line["birth"] = datetime.datetime.strptime(line["birth"], "%d.%m.%Y")
        db.append(line)


def cond(value1, op, value2):
    match op:
        case ">":
            return value1 > value2
        case ">=":
            return value1 >= value2
        case "<":
            return value1 < value2
        case "<=":
            return value1 <= value2
        case "==":
            return value1 == value2
        case "!=":
            return value1 != value2


def select(condition=None):
    if condition is None:
        return sorted(
            [
                {
                    "id": line["id"],
                    "name": line["name"],
                    "birth": line["birth"].strftime("%d.%m.%Y"),
                }
                for line in db
            ],
            key=lambda s: s["id"],
        )

    name, op, value = condition.split()
    if name == "id":
        value = int(value)
    if name == "birth":
        value = datetime.datetime.strptime(value, "%d.%m.%Y")
    return sorted(
        [
            {
                "id": line["id"],
                "name": line["name"],
                "birth": line["birth"].strftime("%d.%m.%Y"),
            }
            for line in db
            if cond(line[name], op, value)
        ],
        key=lambda s: s["id"],
    )


insert({"id": 1, "name": "Ann", "birth": "01.03.2001"})
insert(
    {"id": 3, "name": "Bob", "birth": "05.03.2002"},
    {"id": 4, "name": "Chuck", "birth": "07.06.2001"},
)
print([user["name"] for user in select()])
print([user["name"] for user in select("name > B")])
insert({"id": 2, "name": "Den", "birth": "29.02.2000"})
print([user["name"] for user in select("name > B")])
print([user["name"] for user in select("id <= 2")])
print(*select("birth > 12.04.2001"), sep="\n")


# import datetime

# db = []


# def insert(*args):
#     for user in args:
#         # Создаём копию, чтобы не менять исходные словари из тестов
#         rec = user.copy()
#         # Парсим дату для корректного сравнения
#         rec["birth"] = datetime.datetime.strptime(rec["birth"], "%d.%m.%Y")
#         db.append(rec)


# def _compare(v1, op, v2):
#     if op == ">":
#         return v1 > v2
#     if op == ">=":
#         return v1 >= v2
#     if op == "<":
#         return v1 < v2
#     if op == "<=":
#         return v1 <= v2
#     return False


# def select(condition=None):
#     # Вспомогательная функция: всегда возвращает словарь со строковой датой
#     def fmt(r):
#         return {
#             "id": r["id"],
#             "name": r["name"],
#             "birth": r["birth"].strftime("%d.%m.%Y"),
#         }

#     # 1. Если условия нет -> возвращаем ВСЕ записи, отформатированные и отсортированные
#     if condition is None:
#         return sorted([fmt(r) for r in db], key=lambda x: x["id"])

#     # 2. Парсинг условия
#     field, op, val_str = condition.split()
#     if field == "id":
#         val = int(val_str)
#     elif field == "birth":
#         val = datetime.datetime.strptime(val_str, "%d.%m.%Y")
#     else:
#         val = val_str

#     # 3. Фильтрация, форматирование и сортировка
#     filtered = [fmt(r) for r in db if _compare(r[field], op, val)]
#     return sorted(filtered, key=lambda x: x["id"])
