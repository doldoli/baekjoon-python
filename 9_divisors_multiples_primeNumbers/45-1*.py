'''
내 코드

    M = int(input())
    N = int(input())

    arr = []
    for i in range(M, N+1):
        for j in range(2, i+1):
            if i % j == 0:
                if i == j:
                    arr.append(i)
                else:
                    break

    if arr:
        print(sum(arr), min(arr), sep= '\n')
    else:
        print(-1)
'''

'''
코드 리뷰 및 개선

    1. 현재 코드는 나눗셈을 2부터 i까지 전부 시도해서 O(N^2)으로 비효율적

개선점
    1. 나눗셈 범위를 √i까지 줄이기
    2. 짝수 건너뛰기, 1 예외 처리(이미 구현되어 있음..)
    3. 리스트 없이 합과 최소값 한번에 구하기

지식
    1. i의 약수는 √i보다 큰 수와 작은 수가 쌍으로 나타남
        -> 즉, j를 √i까지만 검사해도 충분
        어떤 합성수 x = a * b가 있다면, 인수 a, b 중 하나는 반드시 ≤ √x.
        이유: 둘 다 √x보다 크면 a*b > √x*√x = x가 되어 모순.
        결론: √x보다 큰 약수만 있는 수는 있을 수 없으므로, √x까지 나눠보고 약수가 하나도 없으면 x는 소수.

    2. 메모리/속도: arr에 소수 저장후 sum/min
        -> 합과 최솟값은 스트리밍으로 구할 수 있음 (메모리 절약, 속도 미세 개선)    
    3. 가독성: if i % j == 0에서 i==j 로 판정하는 것 대신
        -> for-else 구문 쓰면 의도가 더 선ㅁ여해짐
'''

'''
개선안1 (isqrt(i) 까지 검사)
'''

import sys
import math

M = int(sys.stdin.readline().strip())
N = int(sys.stdin.readline().strip())

def is_prime(x: int) -> bool:
    if x < 2:
        return False
    if x == 2:
        return True
    if x % 2 == 0:
        return False
    r = math.isqrt(x) # int(√x) -> 정확 / 빠름
    for d in range(3, r + 1, 2): # 홀수만 확인
        if x % d == 0:
            return False
    return True

total = 0
min_prime = None

for v in range(M, N + 1):
    if is_prime(v):
        total += v
        if min_prime is None:
            min_prime = v

if min_prime is None:
    print(-1)
else:
    print(total, min_prime, sep = '\n')

'''
개선안2 (에라토스테네스의 체)
'''

import sys
import math

M = int(sys.stdin.readline().strip())
N = int(sys.stdin.readline().strip())

is_composite = [False] * (N + 1)
if N >= 0:
    is_composite[0] = True
if N >= 1:
    is_composite[1] = True

# 체
limit = math.isqrt(N)
for p in range(2, limit + 1):
    if not is_composite[p]:
        start = p * p
        # 슬라이스 할당으로 배수 일괄 마킹 (빠름)
        is_composite[start : N + 1 : p] = [True] * (((N - start) // p) + 1)

# 결과 집계
total = 0
min_prime = None
for x in range(M, N + 1):
    if not is_composite[x]:
        total += x
        if min_prime is None:
            min_prime = x

if min_prime is None:
    print(-1)
else:
    print(total)
    print(min_prime)