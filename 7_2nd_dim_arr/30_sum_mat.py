n, m = map(int, input().split())

mat_A = [list(map(int, input().split())) for _ in range(n)]
mat_B = [list(map(int, input().split())) for _ in range(n)]

tmp = [mat_A[i][j] + mat_B[i][j] for i in range(n) for j in range(m)]

res = [[0]*m for _ in range(n)]

for i in range(n):
    for j in range(m):
        res[i][j] = tmp.pop(0)

for i in range(n):
    print(" ".join(list(map(str, res[i]))))

'''
tmp는 flatten 된 1차원 리스트
tmp.pop(0)은 O(N) 시간 복잡도를 가짐
--> 비효율적인 공간, 시간 낭비

개선: 바로 이중 리스트를 생성할 수 있음
-> res = [[mat_A[i][j] + mat_B[i][j] for j in range(m)] for i in range(n)]

출력 개선
for row in res:
    print(*row)
-> print(*row)는 각 원소를 공백으로 구분해서 출력함
'''