'''
개선점
    1. 시간복잡도
        - 현재 약수 탐색이 2...N-1 까지라 비효울적
        - 대응 약수 포함 구현 권장
    2. 변수명 충돌
        - sum은 파이썬 내장함수 이름과 같으니 div_sum 같이 충돌 피하는 것 권장

로직 개선
    1. 대응 약수 구현
        - i를 2...sqrt(N) 까지만 순회
'''

'''
개선 코드
'''

import sys
import math

def analyze(n: int):
    # 약수 합과 목록(자기 자신 제외)
    div_sum = 1
    divisors = [1]

    # n이 2보다 큰 자연수라는 문제 가정
    # sqrt(N) 까지 탐색

    limit = int(math.isqrt(n))
    for i in range(2, limit + 1):
        if n % i == 0:
            j = n // i
            if i == j:
                div_sum += i
                divisors.append(i)
            else:
                div_sum += i + j
                divisors.extend([i, j])

            # 프루닝: 완전수 불가능 확정시 조기 종료
            if div_sum > n:
                return False, []
    
    if div_sum == n:
        # 오름차순 정렬 (1 포함, n 제외)
        divisors.sort()
        return True, divisors
    else:
        return False, []

def main():
    for line in sys.stdin:
        s = line.strip()
        if not s:
            continue
        n = int(s)
        if n == -1:
            break

        if n <= 2:
            print(f"{n} is NOT perfect.")
            continue

        is_perfect, divisors = analyze(n)
        if is_perfect:
            parts = " + ".join(map(str, divisors))
            print(f"{n} = {parts}")
        else:
            print(f"{n} is NOT perfect.")

if __name__ == "__main__":
    main()