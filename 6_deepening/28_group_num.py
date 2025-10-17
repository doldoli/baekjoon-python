# 6-7 (1316)
# 논리력, 원리, 거기로 들어가기

import sys

N = int(input())
count = 0 # 프로그램 전체 쭉 돌며 각 case에 대해 그룹 문자열 갯수 저장

for _ in range(N):
    freq_arr = [0 for _ in range(26)]
    
    word = sys.stdin.readline().strip()

    for ch in word:
        freq_arr[ord(ch) - ord('a')] += 1
    # 빈도수 저장

    group_num_ch = 0 # 그룹 문자 갯수

    for ch in set(word): # 문자열을 이루는 각 문자에 대해
        freq = int(freq_arr[ord(ch) - ord('a')]) # 특정 단어 빈도수

        # 특정 문자에 대해 그 문자의 빈도수만큼 문자가 연속되어서 나오는지 확인
        # 맞으면 group_num_ch + 1
        # 아니면 다시 20번 줄로 돌아가 다른 문자에 대해 조건 검사
        ch_index = word.find(ch)
        if word[ch_index : ch_index + freq] == ch * freq:
            pass
        else: continue
        
        group_num_ch += 1
             
    # 그룹문자에 해당하는 문자 갯수와 전체 문자열의 문자 갯수가 일치하나?
    # 일치하면 count(그룹 문자열 갯수) + 1
    if group_num_ch == len(set(word)): 
        count += 1

print(count) # 그룹 문자열 갯수 출력

# 한번 쭉 순회하면서 빈도수 저장하고 그 문자 만났을때 그 수 만큼 연속해서 나오나? -> 1번 로직 (Ok)
# 아니면 첨부터 가면서 특정 문자 만났을 때 그 문자 개수 찾고, 그 수만큼 연속되나? 찾기 -> 2번 로직 (비슷하긴 한데 비효율적)
# 아니면 set으로 나오는 문자만 정리 후 각 문자에 대한 빈도수만 저장해서 간단화 할수도? -> 이건 1번 로직의 다른 표현 (리스트 대신 딕셔너리로 빈도수 저장법)
# 1번 로직부터 고고