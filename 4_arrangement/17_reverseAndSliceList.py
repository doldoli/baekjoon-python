#4-9(10811), 배열 -> 입력 버퍼의 이해
n, m = map(int, input().split())
baskets = list(range(1, n+1))


for _ in range(m): #m개의 줄에 몇번 반복할 지 주어짐.
    i, j = map(int, input().split())
    baskets[i-1:j] = reversed(baskets[i-1:j])

print(*baskets)