# 100 * 100 크기의 도화지 초기화
paper = [[0] * 100 for _ in range(100)]

n = int(input())

for _ in range(n):
    x, y = map(int, input().split())
    for row in range(x, x + 10):
        for col in range(y, y + 10):
            paper[row][col] = 1 # 단순히 덮었다는 표시만

# 넓이 계산: 1로 표시된 칸의 개수
area = sum(row.count(1) for row in paper)
print(area)