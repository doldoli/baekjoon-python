'''
for _ in range(5):
    a, b = map(int, input().split())
    print(a + b)
'''
'''
    import sys

for line in sys.stdin:
    # map(int, line.split())는 공백으로 구분된 문자열들을 각각 int로 변환합니다.
    # 예: "1 1" -> A=1, B=1
    A, B = map(int, line.split()) # line.strip()은 split()이 공백을 잘 처리해주므로 생략 가능할 때도 있음
    print(A + B)
    '''

import sys
for line in sys.stdin:
    a, b = map(int, line.split())
    print(a+b)

while True:
    try:
        a, b = map(int, input().split())
        print(a+b)
    except EOFError:
        break