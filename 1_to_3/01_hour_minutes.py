# 0 ≤ H ≤ 23, 0 ≤ M ≤ 59

H, M = map(int, input().split())

if M >= 45:
    new_H = H
    new_M = M - 45
elif H > 0:
    new_H = H - 1
    new_M = (60 + M) - 45
else:
    new_H = 23
    new_M = (60 + M) - 45

print(new_H, new_M)

#1. 조건문 로직 간소화
'''
# 0 ≤ H ≤ 23, 0 ≤ M ≤ 59

H, M = map(int, input().split())

# 먼저 분(M)에서 45를 뺀다.
M -= 45

# 만약 분(M)이 음수가 되었다면 (즉, 45분보다 작았다면)
if M < 0:
    # 분(M)에 60을 더해 양수로 만들고 (시간에서 빌려옴)
    M += 60
    # 시간(H)을 1 뺀다.
    H -= 1

    # 만약 시간(H)마저 음수가 되었다면 (즉, 0시에서 1시간을 뺀 경우)
    if H < 0:
        # 시간(H)을 23시로 설정한다.
        H = 23

print(H, M)
'''

#2. 전체 분으로 계산 후 변환(시간 계산할 때 자주 쓰임)
'''
H, M = map(int, input().split())

total_minute = H * 60 + M
total_minutes -= 45

if total_minutes < 0:
    total_minutes += 24 * 60

new_H = total_minutes // 60
new_M = total_minutes % 60

print*(new_H, new_M)
'''