N = int(input())

arr = list(map(int, input().split()))

cnt = 0
for i in range(N):
    for j in range(2, arr[i]+1):
        if arr[i] % j == 0:
            if arr[i] == j:
                cnt += 1
            else:
                break
print(cnt)