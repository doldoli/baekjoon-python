mat = [input() for _ in range(5)]

max_len = len(mat[0])
res = ""

for i in range(1, 5):
    if max_len >= len(mat[i]):
        continue
    else:
        max_len = len(mat[i])

for col in range(max_len):
    for row in range(5):
        if len(mat[row]) >= col + 1:
            res += mat[row][col]
        else:
            continue

print(res)

'''
개선점
1. max_len 계산 부분 -> max(len(row) for row in mat) # 제너레이터 표ㄴㅣㄱ
2. if len(mat[row]) >= col + 1: 보다
    col < len(mat[row])로 쓰는 게 훨씬 좋은 표현
3. else: continue는 불필요한 문장

참고:
str += char 같은 문자열 덧셈은 불변 객체라 매번 새로운 문자열을 만들어내기에 비효울적
따라서 리스트에 .append()로 모았다가 .join()을 사용하는 게 권장됨
'''