# def recursive_sum(*args):
#     if len(args) == 0:
#         return 0
#     return args[-1] + recursive_sum(*args[:-1])


# result = recursive_sum(7, 1, 3, 2, 10)
# print(result)


# def recursive_digit_sum(n):
#     if n == 0:
#         return 0
#     return n % 10 + recursive_digit_sum(n // 10)


# result = recursive_digit_sum(7321346)
# print(result)


# def make_equation(*args):
#     if len(args) == 1:
#         return f"{args[0]}"
#     return f"({make_equation(*args[:-1])}) * x + {args[-1]}"


# result = make_equation(3, 2, 1)
# print(result)


# def answer(func):
#     def decorated(*args, **kwargs):
#         return f"Результат функции: {func(*args, **kwargs)}"

#     return decorated


# @answer
# def get_letters(text: str) -> str:
#     return "".join(sorted(set(filter(str.isalpha, text.lower()))))


# print(get_letters("Hello, world!"))
# print(get_letters("Декораторы это круто =)"))


# def result_accumulator(func):
#     queue = []

#     def decorated(*args, method="accumulate"):
#         nonlocal queue
#         queue.append(func(*args))
#         if method == "drop":
#             res = queue
#             queue = []
#             return res

#     return decorated


# @result_accumulator
# def get_letters(text: str) -> str:
#     return "".join(sorted(set(filter(str.isalpha, text.lower()))))


# print(get_letters("Hello, world!"))
# print(get_letters("Декораторы это круто =)"))
# print(get_letters("Ехали медведи на велосипеде", method="drop"))


# def merge(a, b):
#     n, m = len(a), len(b)
#     res = []
#     L = 0
#     R = 0

#     while L < n and R < m:
#         if a[L] < b[R]:
#             res.append(a[L])
#             L += 1
#         else:
#             res.append(b[R])
#             R += 1
#     while L < n:
#         res.append(a[L])
#         L += 1
#     while R < m:
#         res.append(b[R])
#         R += 1

#     return res


# def merge_sort(numbers):
#     if len(numbers) == 1:
#         return [numbers[0]]
#     M = len(numbers) // 2

#     L = merge_sort(numbers[:M])
#     R = merge_sort(numbers[M:])

#     return merge(L, R)


# result = merge_sort([3, 2, 1])
# print(result)


# def same_type(func):
#     def decorated(*args, **kwargs):
#         types = {type(x) for x in args}
#         if len(types) == 1:
#             return func(*args, **kwargs)
#         else:
#             print("Обнаружены различные типы данных")

#     return decorated


# @same_type
# def combine_text(*words):
#     return " ".join(words)


# print(combine_text("Hello,", "world!") or "Fail")
# print(combine_text(2, "+", 2, "=", 4) or "Fail")
# print(combine_text("Список из 30", 0, "можно получить так", [0] * 30) or "Fail")


# def fibonacci(n):
#     n1, n2 = 0, 1
#     for _ in range(n):
#         yield n1
#         n1, n2 = n2, n1 + n2


# print(*fibonacci(10), sep=", ")
# import itertools

# print(*([_, x] for _, x in zip(range(5), itertools.cycle([1, 2, 3]))))


# def cycle(numbers):
#     i = 0
#     while True:
#         yield numbers[i % len(numbers)]
#         i += 1


# print(*(x for _, x in zip(range(15), cycle([1, 2, 3, 4]))))
def make_linear(LIST):
    res = []
    for elem in LIST:
        if isinstance(elem, list):
            res.extend(make_linear(elem))
        else:
            res.append(elem)
    return res


result = make_linear([1, [2, [3, 4]], 5, 6])
print(result)
