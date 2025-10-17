X = int(input())
N = int(input())

result = 0
for i in range(N):
    a, b = map(int, input().split())
    result += a * b

if X == result:
    print("Yes")
else: print("No")

'''
X = int(input())
N = int(input())

calculated_total = 0 # 변수명을 좀 더 명확하게 변경 (선택 사항)
for _ in range(N):    # 반복 변수 i를 사용하지 않으므로 _ 로 변경 (관례)
    a, b = map(int, input().split())
    calculated_total += a * b

# 조건부 표현식 사용
print("Yes" if X == calculated_total else "No")
'''

'''
X = int(input())
N = int(input())

# 제너레이터 표현식을 사용하여 각 줄을 읽고 계산한 값을 sum()에 전달
calculated_total = sum(
    int(a) * int(b)
    for _ in range(N)
    for a, b in [input().split()] # 각 반복마다 input().split() 결과를 a, b에 할당
)
# 참고: 위 for a, b in [...] 부분은 약간技巧的입니다.
#      더 명확하게 하려면 아래처럼 함수를 사용할 수도 있습니다.

# # 또는 함수/람다 활용 (가독성 측면에서 더 나을 수 있음)
# def read_and_calculate():
#     a, b = map(int, input().split())
#     return a * b
# calculated_total = sum(read_and_calculate() for _ in range(N))

print("Yes" if X == calculated_total else "No")
'''