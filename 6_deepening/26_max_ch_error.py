#(1157)

A_to_Z_list = [0 for _ in range(27)]
for i in range(65, 91): 
    A_to_Z_list[i - 65] = chr(i)

s = input().upper()

'''
for ch in A_to_Z_list: # 최댓값 저장 후 비교해서 넣기, 해봐야 27개
    if s.count(ch) >= max(count_ch):
        count_ch.append(ch)
        # 새로운 최댓값 추가 되면 나머지 버릴 수 있나?
        # 근데 이렇게 하면 단어의 길이가 커질 때 여러번 단어를 순회해야함
'''

# 첫번 째 알파벳 갯수 -> max 값
# 두번 째 알파벳 갯수 -> 첫번째와 비교후 새로운 max or 버려. 
# 만약에 버려지면 동일 알파벳은 문자열에서 모두 삭제한다.
# 삭제 후 만들어진 새로우 문자열에 대해 위 1, 2번 반복

max_count = s.count(s[0])
max_dict = {}

for ch in s:
    if s.count(ch) >= max_count: 
        # s.count(ch) 시 문자열 s의 길이만큼 반복
        # s.count() 자체도 문자열 전체를 스캔하므로 O(N)의 시간이 걸림
        # 따라서 이 부분은 O(N^2)의 시간 복잡도 가짐

        max_count = s.count(ch)
        max_dict[ch] = max_count # 해봐야 26개
        s = s.strip(ch) # 맨 앞과 맨 뒤에서 ch 문자 제거
        # 반복중인 시퀀스 s를 수정하는 것은 예기치 않은 결과 초래
        # s.replcae(ch, "") 를 써도 루프 내에서 문자열 계속 생성하므로 비효율적

    elif s.count(ch) < max_count:
        s = s.strip(ch)

max_value = max(max_dict.values())

if list(max_dict.values()).count(max_value) >= 2:
    print("?")
else: 
    for i, j in max_dict.items():
        if  j == max_value:
            print(i)

# 개선??
'''
개선 방향: 각 알파벳의 빈도수를 먼저 한 번에 계산한 후,
        그 결과를 바탕으로 가장 많이 나온 알파벳을 찾는 것

내 문제점 : 문자열 전체를 여러번 순회하는 것보다 훨씬 나음

1. 입력 문자열을 대문자로 통일
2. 알파벳 각 문자의 빈도수를 저장할 자료구조 준비
3. 문자열을 한 번 순회하면서 각 문자의 빈도수 증가
4. 계산된 빈도수 중에서 최댓값 찾기
5. 최댓값에 해당하는 문작 여러 개 인지 확인
    - 1개면 해당 문자 출력
    - 2개 이상이면 ? 출력
'''