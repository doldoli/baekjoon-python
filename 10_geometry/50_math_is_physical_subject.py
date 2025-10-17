import sys

N = int(sys.stdin.readline().strip())


# 상수로 처리되는 것: N + 1 -> @ + 1 + 2 + N
# 근데 하나씩 더해서 처리한다 ? 개 비효율적
# 그래서 규칙 -> 가로 길이 : N * 1 세로: 2 * N, 마지막 블럭 가로길이: N

if N == 1: 
    print(4)
else:
    print(4 * N)