'''
방법 1: 이전 문자와 비교하며 Set 사용
단어를 순회하면서 다음 규칙을 따릅니다:

현재 문자가 이전 문자와 같다면 계속 진행합니다 (연속된 그룹).
현재 문자가 이전 문자와 다르다면:
a. 이전에 "끝난 그룹"으로 등록된 문자 목록(Set)에 현재 문자가 이미 있는지 확인합니다.
b. 만약 있다면, 그룹 단어가 아닙니다.
c. 없다면, 이전 문자를 "끝난 그룹" 문자 목록에 추가하고, 현재 문자를 새로운 이전 문자로 설정합니다.
'''


import sys

N = int(sys.stdin.readline())
group_word_count = 0

for _ in range(N):
    word = sys.stdin.readline().strip()
    
    if not word: # 문제 조건상 빈 문자열은 없음
        continue

    is_group_word = True
    # 이전에 등장했고, 그 그룹이 끝난 문자들을 저장하는 set
    finished_char_groups = set() 
    
    # 단어의 첫번째 문자를 prev_char로 초기화
    prev_char = word[0] 
    
    # 두번째 문자부터 순회 (단어 길이가 1이면 루프 실행 안됨)
    for i in range(1, len(word)): 
        current_char = word[i]
        
        if current_char == prev_char:
            # 문자가 이전 문자와 같으면, 같은 그룹이므로 계속 진행
            pass
        else:
            # 문자가 이전 문자와 다르면, 이전 문자의 그룹은 여기서 끝남
            finished_char_groups.add(prev_char)
            
            # 새로 등장한 current_char가 이미 끝난 그룹 목록에 있다면 그룹 단어가 아님
            if current_char in finished_char_groups:
                is_group_word = False
                break 
        
        prev_char = current_char # 다음 반복을 위해 prev_char 업데이트
            
    if is_group_word:
        group_word_count += 1
        
print(group_word_count)