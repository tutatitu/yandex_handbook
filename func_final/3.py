import json

data = []
with open("app.log") as f:
    for line in f:
        log_entry = json.loads(line.strip())
        data.append(log_entry)

users = set()
answers = dict()
for line in data:
    params = line["params"]
    name = params["name"]
    task = params["task"]
    users.add(name)
    answers[task] = answers.get(task, 0) + 1

users = list(users)
users.sort()
answers = dict(sorted(answers.items(), key=lambda s: s[0]))
most_popular_task = max(answers.items(), key=lambda s: s[1])
print("Analytics Results:")
print(f"Unique users who solved tasks: {len(users)}")
print(f"Unique users list: {', '.join(users)}")
print(f"Task popularity: {answers}")
print(
    f"Most popular task: '{most_popular_task[0]}' with {most_popular_task[1]} attempts"
)
