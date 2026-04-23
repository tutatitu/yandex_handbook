import csv
import datetime

dir = "files"
with open(f"{dir}/class_user_link.csv", "r", encoding="utf-8") as f:
    class_user_link = list(csv.DictReader(f))

with open(f"{dir}/test.csv", "r", encoding="utf-8") as f:
    test = list(csv.DictReader(f))

with open(f"{dir}/test_class_user_link.csv", "r", encoding="utf-8") as f:
    test_class_user_link = list(csv.DictReader(f))

with open(f"{dir}/test_attempt.csv", "r", encoding="utf-8") as f:
    test_attempt = list(csv.DictReader(f))

user_id, class_id = input().split()
class_user_link_id = [
    s["id"]
    for s in class_user_link
    if s["user_id"] == user_id and s["class_id"] == class_id
]
# print(class_user_link_id)

tests_id = [
    s["test_id"]
    for s in test_class_user_link
    if s["class_user_link_id"] in class_user_link_id
]

# print(tests_id)

test_class_user_link_id = [
    s["id"]
    for s in test_class_user_link
    if s["class_user_link_id"] in class_user_link_id
]

# print(test_class_user_link_id)


tests_data = [
    datetime.datetime.strptime(s["datetime_started"], "%d.%m.%Y %H:%M:%S")
    for s in test_class_user_link
    if s["class_user_link_id"] in class_user_link_id
]
# print(type(tests_data[0]))
# print(tests_data)

tests_title = [s["title"] for s in test if s["id"] in tests_id]

# print(tests_title)

tests_flag = [
    s["flag_is_finished"]
    for s in test_attempt
    if s["test_class_user_link_id"] in test_class_user_link_id
]

# print(tests_flag)

X, Y = len([x for x in tests_flag if x == "TRUE"]), len(tests_id)

print(f"{X}/{Y}")

tests_info = [
    [tests_data[i], tests_title[i], tests_flag[i]] for i in range(len(tests_id))
]

# print(tests_info)

tests_info.sort(reverse=True)

for s in tests_info:
    print(s[1], s[0].strftime("%d.%m.%y"), s[2])
# data = {dict("datetime_started":tests_data[i], "test_name": tests_title[i], "test_completed":tests_flag[i]) for i in range(len(tests_id))}
# assigned_tests = []

# for j in range(len(tests_id)):
#     data = {
#         "datetime_started": tests_data[j],
#         "test_name": tests_title[j],
#         "test_completed": tests_flag[j],
#     }
#     for i, assigned_test in enumerate(assigned_tests):
#         if assigned_test["datetime_started"] < data["datetime_started"] or (
#             assigned_test["datetime_started"] == data["datetime_started"]
#             and assigned_test["test_name"] > data["test_name"]
#         ):
#             assigned_tests.insert(i, data)
#             break
#     else:
#         assigned_tests.append(data)

# for test in assigned_tests:
#     print(
#         f"{test['test_name']} {test['datetime_started'].strftime('%d.%m.%y')} {test['test_completed']}"
#     )
