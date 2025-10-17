'''
a, b, v = map(int, input().split())

days = 1
tot_dis = (a - b) * days

if (v-a) < (a-b):
    days = 2
else:
    days = (v-a) // (a-b) + 1
print(days)
'''

'''
기존의 내 코드의 문제점
1. (a-b)*days + a > v 가 아니라 등호도 붙여줘서 >= 의 부등식을 사용했어야 함
2. (v-a) // (a-b) + 1 은 올림이 아니라 내림임.
-> 따라서 올림인 ceil()을 썼어야 함.-> ceil(n/d) == (n+d-1) // d
'''

a, b, v = map(int, input().split())

if v <= a:           # 첫날 낮에 바로 도달
    print(1)
else:
    # k = ceil((v - a) / (a - b))
    k = (v - a + (a - b) - 1) // (a - b)
    print(k + 1)

'''
A, B, V = map(int, input().split())

x = (V-B)/(A-B)
if x == int(x):
    print(int(x))
else:
    print(int(x) + 1)

먼저 달팽이는 낮에 나무막대에 다 올라갈 것이다.

그럼 도달하는 날을 x일이라고 했을 때, 총 올라가는 횟수는 x번, 내려오는 횟수는 (x-1)번이 될 것이다.

 

이를 바탕으로 식을 세워보면

Ax - B(x-1) = V 가 될 것이고, 이를 x에 대한 식으로 정리한다면

x = (V-B)/(A-B) 가 될 것이다.

 

이 x가 x의 정수형과 같다면, (즉, x가 나누어 떨어진다면)

달팽이는 x일에 다 올라갈 것이다.

그렇지 않다면, 달팽이는 하루 더 지나서 나무막대에 다 올라갈 것이다.

 

이유를 들어보자면, (V-B)/(A-B)가 7.0이면 달팽이는 7일만에 올라가는 것이지만,

(V-B)/(A-B)가 7.4라면, 7.4일이라는 일은 없으므로, 달팽이는 8일만에 올라가게 되기 때문이다.
'''