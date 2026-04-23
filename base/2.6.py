# N, M, Q, cw, sw, hw, tw = map(int, input().split())
# print(M)
# print(N)
# print(cw)
# print(sw)
# print(hw)
# print(tw)
# print(Q)


# N, M, Q, cw, sw, hw, tw = map(int, input().split())

# name = input()

# sum = 0
# for i in range(M):
#     a, b, c, d = map(int, input().split(","))
#     sum += a * cw + b * sw + c * hw + d * tw

# if M < 1 or cw < 1 or sw < 1 or hw < 1 or tw < 1 or sum > Q:
#     print("Во введённых данных ошибка")
#     exit(0)

# percent = round(sum / Q * 100)
# print(f"{name} {percent}%")


N, M, Q, cw, sw, hw, tw = map(int, input().split())
top1 = -1
name1 = ""
top2 = -1
name2 = ""
top3 = -1
name3 = ""
summ = 0
mi = 100000000000000

for i in range(N):
    name = input()

    sum = 0
    for i in range(M):
        a, b, c, d = map(int, input().split(","))
        sum += a * cw + b * sw + c * hw + d * tw

    percent = sum / Q * 100
    summ += percent
    mi = min(mi, round(percent))
    # print(percent)
    # print(top1, top2, top3)
    if percent > top1:
        top3 = top2
        name3 = name2
        top2 = top1
        name2 = name1
        top1 = percent
        name1 = name
    elif percent > top2:
        top3 = top2
        name3 = name2
        top2 = percent
        name2 = name
    elif percent > top3:
        top3 = percent
        name3 = name

if N < 3 or M < 1 or cw < 1 or sw < 1 or hw < 1 or tw < 1 or top1 > Q:
    print("Во введённых данных ошибка")
    exit(0)

top1 = round(top1)
top2 = round(top2)
top3 = round(top3)

avg = round(summ / N)

print(top1, avg, mi)

print(f"{name1} {top1}%")
print(f"{name2} {top2}%")
print(f"{name3} {top3}%")

if avg > 50:
    print("Курс усваивается хорошо")
else:
    print("Курс усваивается плохо")
