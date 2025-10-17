# 리스트로 받아서 그 요소 중 겹치는 게 있나 ?
list_1 = input().split()
a, b, c = map(int, list_1)

if len(set(list_1)) == 1:
    result = 10000 + a*1000
elif len(set(list_1)) == 2:
    if a == b:
        result = 1000 + a*100
    elif a == c:
        result = 1000 + a*100
    else:
        result = 1000 + b*100
else:
    result = max(a, b, c) * 100

print(result)