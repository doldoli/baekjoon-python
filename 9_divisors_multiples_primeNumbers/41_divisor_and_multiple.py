import sys

for raw_line in sys.stdin:
    line = raw_line.strip()
    a, b = map(int, line.split())
    if a == 0 and b == 0:
        break

    if b / a == int(b / a):
        print("factor")
    elif a / b == int(a / b):
        print("multiple")
    else:
        print("neither")

# 애초에 조건 검사할 때 0나눗셈은 하면 오류나니까 초반에 EOF 구문을 걸어주기.