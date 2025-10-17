arr = [[0] * 100 for _ in range(100)]

n = int(input())

for _ in range(n):
    width, length = map(int, input().split())
    for row in range(length , length + 10):
        for col in range(width, width + 10):
            arr[row][col] += 1

res = 0

for row in range(100):
    for col in range(100):
        if arr[row][col] != 0:
            res += 1

print(res)

'''
개선점 
1. line 9에 += 1 이 아니라 그냥 = 1로 처리해도 괜찮음
-> 덮인 부분이 뭔지만 알면 되지, 몇번 중복됐느냐는 중요한 요소가 아니기 떄문

2. line 13 ~ 16에 카운팅 로직을 제너레이터와 .count()를 이용해서 단순화 가능
-> sum(row.count(1) for row in mat)

3. 변수 이름 구체화
-> arr -> paper, res -> area
'''