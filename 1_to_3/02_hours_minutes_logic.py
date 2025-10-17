# 시작 시각과 오븐구이 하는데 필요한 시간이 분단위로 주어짐.
A, B = map(int, input().split())
C = int(input())

total_minutes = A * 60 + B + C

if total_minutes >= 1440:
    total_minutes -= 1440

H = total_minutes // 60
M = total_minutes % 60
print(H, M)