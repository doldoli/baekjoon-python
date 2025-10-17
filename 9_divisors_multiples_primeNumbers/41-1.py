'''
개선점
    1. 나눗셈(/)로 정수 여부를 판별하는 로직은 모듈로(%)로 나누어떨어짐을 확인하는 게 정석
    -> /는 부동소수점 나눗셈이라서 정밀도 문제로 오답이 날 수도(범위가 <= 10000이라 사실 그럴 확률은 낮지만 %를 쓰는 게 맞다)
    2. a==0 이나 b==0 인 줄에서 % 나 /를 하면 ZeroDivisionError 가 나므로 종료 판정 후에 연산을 해야함
'''

'''
약수와 배수
    - 어떤 자연수 p와 q가 있을 때, 만일 p를 q로 나누었을 때 나머지가 0이면 q는 p의 약수
'''

import sys

for raw_line in sys.stdin:
    line = raw_line.strip()
    if not line:
        continue # 공백 라인 방지
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        break

    if b % a == 0:
        print("factror")
    elif a % b == 0:
        print("multiple")
    else:
        print("neither")

'''
한 줄 버전(입력 함수 사용 선호 시)
'''

while True:
    a, b = map(int, input().split())
    if a == 0 and b == 0:
        break
    print("factor" if b % a == 0 else "multiple" if a % b == 0 else "neither")

'''
참고
1. if a, b == 0, 0: 으로 쓰면 안되나 ?
    -> 안된다. 조건식이라는 문맥 안에서 , 가 쓰였기 때문에
    파이썬은 이를 튜플 전체 비교가 아니라 연산자 체인(==)과 콤마 튜플 혼합으로 이해함

    즉, (a,(b == 0), 0) 으로 해석된다.
    따라서 (a, b) == (0, 0)으로 써야함!

    결론: 파이썬에서 ,는 튜플을 마들지만 연산자가 섞여 있으면 우선순위 규칙에 따라 해석이 달라지기에 괄호를 붙여주자
'''

'''
참고
2. 조건부 표현식(삼항 연산자)
    기본 형태: 
    x if 조건 else y

    조건이 True면 결과는 x
    조건이 False면 결과는 y

    이 전체가 값이 되기에 print()로 바로 출력 가능

- 이 코드에서의 조건부 표현식 중첩
    "factor" if (b % a == 0)
    else "multiple if (a % b == 0)
    else "neither"

    이는

    if b % a == 0:
        print("factor")
    elif a % b == 0:
        print("multiple")
    else:
        print("neither")

    와 완전히 동일하다.

- 결합 규칙: 오른쪽 결합
    A if c1 else B if c2 else C
    는 
    A if c1 else (B if c2 else C)
    로 해석된다.
    즉, 괄호 없이 써도 위와 동일한 의미가 되며, 앞이 거짓이면 뒤의 삼항을 평가한다는 구조.
    즉, 지연 평가를 한다는 것(필요한 가지만 평가)

- 언제 이런 표현식을 쓰나 ?
    2개 정도의 단순 분기. 더 복잡해지면 if/elif/else가 읽기 더 좋다
'''