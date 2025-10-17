'''
개선포인트
    1. 변수명 가독성
        - width, height 는 의미가 살짝 달라서 좌표명 그대로 xi, yi or x_i, y_i가 더 직관적
    2. 불필요한 중복 count 호출
        - n의 범위가 작아서 괜찮지만 줄이는게 나음
    3. 초기화 안정성
        - x4, y4가 반드시 한번 등장하는 값이지만 방어적으로 x4, y4 = None 으로 초기화 해두는 습관 좋음
    4. 조기 종료
        - 원하는 값 찾으면 break
    5. XOR (베타적 논리합) 사용시 깔끔하게 코드 작성 가능
'''

'''
개선코드1 (XOR)
    1. XOR은 두 비트가 서로 다를 때 1, 같을 때 0이다.
    2. 따라서 a ^ a = 0 (같은 값을 두 번 XOR 하면 0. 모두 같은 비트기에 0)
    3. a ^ 0 = a(0은 아무것도 안한 것과 같다)
    4. 교환, 결합법칙 성립
    5. 자기 역원: x ^ y ^ y = x
    6. ^는 파이썬에서 XOR 연산자

    따라서 a ^ a ^ b = b꼴이기에 XOR연산하면 나머지 하나의 값만 남는다
'''

pts = [tuple(map(int, input().split())) for _ in range(3)]

# XOR 축약
x4 = pts[0][0] ^ pts[1][0] ^ pts[2][0]
y4 = pts[0][1] ^ pts[1][1] ^ pts[2][1]

print(x4, y4)


'''
개선코드2 (내 코드 수정, 제너레이터)
'''

x, y = [], []
for i in range(3):
    xi, yi = map(int, input().split())
    x.append(xi)
    y.append(yi)

x4 = next(v for v in x if x.count(v) == 1)
y4 = next(v for v in y if y.count(v) == 1)

print(x4, y4)