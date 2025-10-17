# 약수로 완전수 찾기 문제

import sys

for line in sys.stdin:
    N = int(line.strip())
    if N == -1: break

    sum = 1
    small = []
    # big  = []

    for i in range(2, N):
        if N % i == 0:
            sum += i
            small.append(i)
            # big.append(N // i)

            if sum> N:
                break
        
    if sum == N:
        print(f"{N} = ", end = "")
        print(1, *small, sep = " + ")
    else: 
        print(f"{N} is NOT perfect.")