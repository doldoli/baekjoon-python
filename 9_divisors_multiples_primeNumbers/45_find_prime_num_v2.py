M = int(input())
N = int(input())

arr = []
for i in range(M, N+1):
    for j in range(2, i+1):
        if i % j == 0:
            if i == j:
                arr.append(i)
            else:
                break

if arr:
    print(sum(arr), min(arr), sep= '\n')
else:
    print(-1)