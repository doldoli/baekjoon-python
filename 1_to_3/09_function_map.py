n = int(input())
number = list(map(int, input().split()))
v = int(input())
count = 0

for i in number:
    if i == 1:
        count += 1

print(count)