N = int(input())
print("long " * (N // 4) + "int")


'''
N = int(input())
repeat_count = N // 4
result_string = f'{"long " * repeat_count}int' # f-string 안에 문자열 곱셈 포함
print(result_string)

# 또는 f-string 안에서 직접 계산
N = int(input())
print(f'{"long " * (N // 4)}int')
'''
'''
N = int(input())
repeat_count = N // 4

for _ in range(repeat_count):
    print("long", end=" ") # 각 "long" 뒤에 공백을 추가하고 줄바꿈은 하지 않음
print("int")             # 마지막에 "int"를 출력하고 줄바꿈
'''
# 메모리 사용량을 극도로 신경 써야 하는 (N이 매우 커서 long_repeat 문자열 자체가 너무 커지는) 경우를 가정한다면, 반복문으로 출력할 수도 있습니다.