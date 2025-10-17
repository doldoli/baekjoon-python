#4-7(5597)
subList = []

for _ in range(28):
    line = int(input())
    subList.append(line)

subList.sort()
not_sub = []

for i in range(1, 31):
    if i not in subList:
        not_sub.append(i)

not_sub.sort()
print(*not_sub, end = "\n")