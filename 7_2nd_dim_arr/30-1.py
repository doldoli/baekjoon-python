n, m = map(int, input().split())

mat_A = [list(map(int, input().split())) for _ in range(n)]
mat_B = [list(map(int, input().split())) for _ in range(n)]

res = [[mat_A[i][j] + mat_B[i][j] for j in range(m)] for i in range(n)]

for row in res:
    print(*row)