import math

def is_prime(x: int) -> bool: # x가 소수인가? 확인하는 함수
    if x < 2:
        return False
    elif x == 2:
        return True
    elif x % 2 == 0:
        return False
    r = math.isqrt(x)
    for d in range(3, r+1, 2): # 홀수만 확인
        if x % d == 0:
            return False
    return True

def main():
    N = int(input())
    if N == 1: # N이 1일때의 예외 처리
        return None
    
    # 1. 2부터 N 까지의 약수중 제일 작은 소수를 찾는다 
    # 2. 그 소수로 N을 나눈 다음 다시 2부터 N // d 까지의 약수중 제일 작은 소수를 찾는다
    # 3. N이 1이되거나 찾은 소수가 1이거나 자기 자신이 될 때까지 반복한다.
    x = 2
    while x <= N:
        if N == 1: break

        if N % x == 0:
            if is_prime(x):
                print(x)
                N //= x
                while N % x == 0:
                    print(x)
                    N //= x
                if N < x:
                    break
                if x == 2:
                    x += 1
                else:
                    x += 2
        else:
            if x == 2:
                x += 1
            else:
                x += 2

if __name__ == "__main__":
    main()