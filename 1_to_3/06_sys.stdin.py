import sys
T = sys.stdin.readline
line = T().strip()

for _ in range(int(line)):
    A, B = map(int, (T().strip()).split())
    print(A + B)