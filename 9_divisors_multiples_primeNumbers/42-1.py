'''
개선점
1. 불필요한 전체 저장
    - k번째까지만 필요하기에, 끝까지(1...N) 전부 저장할 필요 없음
    - "k번쨰를 찾으면 즉시 종료"하면 더 효율적이고 의도 또렷
2. 시간 복잡도 최적화
    - 약수는 짝으로 생기기에 √N까지만 보면 충분(약수 - 쌍 기법) -> 즉 O(N) -> O(√N)으로 줄일 수 있다
'''

import sys

N, K = map(int, sys.stdin.readline().split())

count = 0
for i in range(1, N + 1):
    if N % i == 0:
        count += 1
        if count == K:
            print(i)
            break
else:
    print(0)

'''
2번째 버전 (√N 약수 - 쌍 기법) 나중에 학습
'''

# !!나중에
# ver. B: √N 최적화 버전 (O(√N))
import sys
from math import isqrt

N, K = map(int, sys.stdin.readline().split())

small = []  # 작은 약수들 (오름차순으로 쌓임)
large = []  # 큰 약수들 (N//i 형태, 나중에 뒤에서부터 사용)

for i in range(1, isqrt(N) + 1):
    if N % i == 0:
        # i는 작은 약수
        small.append(i)
        if len(small) == K:
            print(i)
            break
        j = N // i
        if j != i:      # 완전제곱수 중복 방지
            large.append(j)
else:
    # 여기 도달 = K번째가 small 쪽에는 없었음
    # 전체 약수 수 = len(small) + len(large)
    # 오름차순 전체에서 K번째가 large 쪽에 있다면,
    # large는 내림차순으로 이어지므로 "뒤에서 (K - len(small))번째"
    idx_in_large_from_back = K - len(small)
    if 1 <= idx_in_large_from_back <= len(large):
        print(large[-idx_in_large_from_back])
    else:
        print(0)
