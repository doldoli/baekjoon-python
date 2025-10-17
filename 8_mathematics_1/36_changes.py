# changes < 5.00
# minimize the number of coins received

import sys

T = int(input())
coins = [25, 10, 5, 1]

for _ in range(T):
    changes = int(sys.stdin.readline().strip())
    res = []
    for coin in coins:
        res.append(changes // coin)
        changes %= coin
    print(*res)

'''
개선점
1. 실수형 사용 지양:
coins = [0.25, 0.10, 0.05, 0.01] 대신
coins = [25, 10, 5, 1] 사용

만약에 부동소수점을 사용하고 입력으로 
3
124
를 넣게 된다면 원래 정답인
4 2 0 4가 아닌 4 2 0 3 이 나오게 되는데 그 이유는
changes %= coin 이 float 오차를 유발해 남은 거스름돈이 0.04가 아니라 0.03999999로 나와
마지막에 0.01로 나누었을 때 4번이 아니라 3번만 나뉜다는 오류 발생
'''