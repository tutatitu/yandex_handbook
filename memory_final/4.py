import csv
import datetime
import json
from pprint import pprint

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
    tests = list(csv.DictReader(f))

with open(f"{dir}/test_task_link.csv", "r", encoding="utf-8") as f:
    test_task_link = list(csv.DictReader(f))

with open(f"{dir}/test_class_user_link.csv", "r", encoding="utf-8") as f:
    test_class_user_link = list(csv.DictReader(f))

with open(f"{dir}/test_attempt.csv", "r", encoding="utf-8") as f:
    test_attempt = list(csv.DictReader(f))

with open(f"{dir}/task_attempt.csv", "r", encoding="utf-8") as f:
    task_attempt = list(csv.DictReader(f))

user_id, class_id = input().split()

# NAME
user_full_name = {s["id"]: s["last_name"] + " " + s["first_name"] for s in user}
full_name = user_full_name[user_id]
info = dict()
info["user"] = {
    "user_id": int(user_id),
    "full_name": full_name,
    "class_id": int(class_id),
}

# print(info)

class_user_link_id = {
    s["id"]
    for s in class_user_link
    if s["user_id"] == user_id and s["class_id"] == class_id
}

tests_flag = {s["test_class_user_link_id"]: s["flag_is_finished"] for s in test_attempt}
tests_title = {s["id"]: s["title"] for s in tests}

assigned_tests = []

for s in test_class_user_link:
    if s["class_user_link_id"] in class_user_link_id:
        test_id = s["test_id"]
        test_class_user_link_id = s["id"]
        test_data = datetime.datetime.strptime(
            s["datetime_started"], "%d.%m.%Y %H:%M:%S"
        )
        test_flag = tests_flag[test_class_user_link_id]
        test_title = tests_title[test_id]
        assigned_tests.append(
            [test_data, test_class_user_link_id, test_id, test_flag, test_title]
        )

if not assigned_tests:
    print("0.0% 0.0%")
    exit()

assigned_tests.sort(reverse=True)
# print(assigned_tests)

# PROGRESS
total = len(assigned_tests)
completed = len([t for t in assigned_tests if t[3] == "TRUE"])
info["progress"] = {
    "tests_completed": completed,
    "tests_total": total,
    "accuracy_average_percent": 0,
}
# print(info)

# TESTS
info["tests"] = []
accuracy = 0
n = 0
for test in assigned_tests:
    test_data = test[0].strftime("%d.%m.%y")
    test_class_user_link_id = test[1]
    test_id = test[2]
    title = test[4]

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

    total, count_answers, count_corr = len(tasks), 0, 0
    time = 0
    info_tasks = []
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

        info_tasks.append(
            {
                "order_number": int(order_number),
                "task_id": int(task_id),
                "is_correct": flag,
            }
        )

    progress_percent = round(count_answers / total * 100, 1) if total > 0 else 0
    correct_percent = (
        round(count_corr / count_answers * 100, 1) if count_answers > 0 else 0.0
    )
    accuracy += correct_percent

    if progress_percent > 0:
        n += 1

    h = time // 3600
    time %= 3600
    m = time // 60
    time %= 60
    s = time

    time = f"{h:02d}:{m:02d}:{s:02d}"

    info["tests"].append(
        {
            "test_id": int(test_id),
            "title": title,
            "tasks": info_tasks,
            "progress_percent": progress_percent,
            "correct_percent": correct_percent,
            "time": time,
            "date_assigned": test_data,
        }
    )
# print(accuracy, completed)
info["progress"]["accuracy_average_percent"] = round(accuracy / n, 1)
# print(info)

# with open("info.json", "w", encoding="utf-8") as f:
#     json.dump(info, f, ensure_ascii=False, indent=4)
# json.dump(records, file_out, ensure_ascii=False, indent=4)

print(json.dumps(info, indent=2, ensure_ascii=False))
# with open("info.json", encoding="utf-8") as f:
#     data = json.load(f)

# print(data)
