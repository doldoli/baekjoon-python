# 개선??
'''
개선 방향: 각 알파벳의 빈도수를 먼저 한 번에 계산한 후,
        그 결과를 바탕으로 가장 많이 나온 알파벳을 찾는 것

내 문제점 : 문자열 전체를 여러번 순회하는 것보다 훨씬 나음, 차라리 한 번 순회
        count 쓰면 쭉 순회해야함, 루프 내에서 s 바꾸는 거 권장 X

1. 입력 문자열을 대문자로 통일
2. 알파벳 각 문자의 빈도수를 저장할 자료구조 준비 (리스트 -> a to z에 대응 or dict)
3. 문자열을 한 번 순회하면서 각 문자의 빈도수 증가
4. 계산된 빈도수 중에서 최댓값 찾기
5. 최댓값에 해당하는 문작 여러 개 인지 확인
    - 1개면 해당 문자 출력
    - 2개 이상이면 ? 출력
'''

s = input().upper()

freq = [0 for _ in range(26)]

for ch in s:
    freq[ord(ch) - ord("A")] += 1

max_count = max(freq)

most_freq_char = ''
is_tie = False

for i in range(26):
    if freq[i] == max_count:
        if most_freq_char == '': # 처음으로 최댓값 문자 찾은 경우
            most_freq_char = chr(ord('A') + i)
        else:
            is_tie = True
            break

if is_tie:
    print("?")
else:
    print(most_freq_char)