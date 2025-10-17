#5-10(5622)
#반복문 간소화 로직 생각해보기
#i번째 다이얼 한 번 - i+1 초 -> 인덱스 j -> j+3 초
# 데이터 어케 저장할까 ? list -> i번쨰 abc ~ / dict??

dial_str_to_num = ["ABC", "DEF", "GHI", "JKL", 
                   "MNO", "PQRS", "TUV", "WXYZ"]

s = input()

count = 0

for ch in s:
    for i in range(8):
        if ch in dial_str_to_num[i]:
            count += i+3

print(count)

#매번 문자를 찾기 위해 내부 반복문을 도는 것을 피하기
#문자 - 시간 매핑 딕셔너리 생성

dial_info = ["ABC", "DEF","GHI", "JKL", 
             'MNO', "PQRS", 'TUV', 'WXYZ']

char_to_time = {} # 빈 딕셔너리 생성

#enumerate 함수 : 순서가 있는 자료형을 입력 받아, 인덱스와 해당 인덱스 값을 하나의 튜플로 만들어 반환해주는 함수
for i, letters_group in enumerate(dial_info):
    time_for_group = i + 3
    for letter in letters_group:
        char_to_time[letter] = time_for_group

s = input()

total_time = 0

for char in s:
    if char in char_to_time:
        total_time += char_to_time[char]

print(total_time)