import csv
import datetime

dir = "files"
with open(f"{dir}/user.csv", "r", encoding="utf-8") as f:
    user = list(csv.DictReader(f))

with open(f"{dir}/class.csv", "r", encoding="utf-8") as f:
    class_ = list(csv.DictReader(f))

with open(f"{dir}/class_user_link.csv", "r", encoding="utf-8") as f:
    class_user_link = list(csv.DictReader(f))

with open(f"{dir}/task.csv", "r", encoding="utf-8") as f:
    task = list(csv.DictReader(f))

with open(f"{dir}/test.csv", "r", encoding="utf-8") as f:
    test = list(csv.DictReader(f))

with open(f"{dir}/test_task_link.csv", "r", encoding="utf-8") as f:
    test_task_link = list(csv.DictReader(f))

with open(f"{dir}/test_class_user_link.csv", "r", encoding="utf-8") as f:
    test_class_user_link = list(csv.DictReader(f))

with open(f"{dir}/test_attempt.csv", "r", encoding="utf-8") as f:
    test_attempt = list(csv.DictReader(f))

with open(f"{dir}/task_attempt.csv", "r", encoding="utf-8") as f:
    task_attempt = list(csv.DictReader(f))

user_id, class_id = input().split()

class_user_link_id = {
    s["id"]
    for s in class_user_link
    if s["user_id"] == user_id and s["class_id"] == class_id
}

assigned_tests = []

for s in test_class_user_link:
    if s["class_user_link_id"] in class_user_link_id:
        test_id = s["test_id"]
        test_class_user_link_id = s["id"]
        test_data = datetime.datetime.strptime(
            s["datetime_started"], "%d.%m.%Y %H:%M:%S"
        )

        assigned_tests.append([test_data, test_class_user_link_id, test_id])

if not assigned_tests:
    print("0.0% 0.0%")
    exit()

assigned_tests.sort(reverse=True)

last_test = assigned_tests[0]
test_id = last_test[2]
test_class_user_link_id = last_test[1]

test_attempt_id = [
    s["id"]
    for s in test_attempt
    if s["test_class_user_link_id"] == test_class_user_link_id
][0]

tasks = [
    [int(s["order_number"]), s["task_id"]]
    for s in test_task_link
    if s["test_id"] == test_id
]

tasks.sort()

task_answer = {
    t["task_id"]: t["answer"]
    for t in task_attempt
    if t["test_attempt_id"] == test_attempt_id
}

task_time = {
    t["task_id"]: t["time_spent"]
    for t in task_attempt
    if t["test_attempt_id"] == test_attempt_id
}
corr_answer = {t["id"]: t["correct_answer"] for t in task}

info = []

total, count_answers, count_corr = len(tasks), 0, 0
time = 0
for t in tasks:
    order_number = t[0]
    task_id = t[1]

    answer = task_answer.get(task_id) or ""
    corr = corr_answer[task_id]
    time += int(task_time.get(task_id) or 0)

    if answer != "":
        count_answers += 1
        if answer == corr:
            count_corr += 1
            flag = "TRUE"
        else:
            flag = "FALSE"
    else:
        flag = "?"

    info.append({"order_number": order_number, "flag": flag, "task_id": task_id})

percent_answers = round(count_answers / total * 100, 1) if total > 0 else 0
percent_corr = round(count_corr / count_answers * 100, 1) if count_answers > 0 else 0.0

print(f"{percent_answers}% {percent_corr}%")


for s in info:
    print(f"{s['order_number']} {s['flag']} {s['task_id']}")

h = time // 3600
time %= 3600
m = time // 60
time %= 60
s = time

print(f"{h:02d}:{m:02d}:{s:02d}")
