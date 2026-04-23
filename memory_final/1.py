import csv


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

print(
    len(user),
    len(class_),
    len(class_user_link),
    len(task),
    len(test),
    len(test_task_link),
    len(test_class_user_link),
    len(test_attempt),
    len(task_attempt),
)
