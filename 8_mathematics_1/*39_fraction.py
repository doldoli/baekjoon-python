x = int(input())

'''
선형탐색 : 1 -> 2 -> 4 -> 7 -> 11 ... 두 수의 합이 2, 3, 4, 5... 
'''

k = 0
s = 0
while s < x:
    k += 1
    s += k # s는 k번째 대각선의 끝 인덱스

offset = s - x # 그 대각선의 끝에서 x까지 거꾸로 떨어진 거리

if k % 2 == 0:  
    num = k - offset
    den = 1 + offset
else:
    num = 1 + offset
    den = k - offset

print(f"{num}/{den}")