mat = [list(map(int, input().split())) for _ in range(9)]

# 딕셔너리로 최대값과 해당 열 저장 후 키값 비교해서 최대의 행 찾기

# 각 행에 대해 최댓값과 해당 열을 찾자. 그리고 각행별로 최댓값을 비교해서 최댓값의 행을 찾고 저장한 열의 정보를 갖고오자
col_dict = {}

for i in range(9):
    max_val = 0
    for j in range(9):
        if mat[i][j] >= max_val:
            max_val = mat[i][j]
            max_col = j + 1

    col_dict[max_col] = max_val
    # 최댓값이 두 개인 경우, 그 중 한 곳의 위치를 출력하면 된다.
# 열들 중에 최댓값과 그 인덱스값으로 최댓값을 갖는 행을 찾자.   
max_val = 0
max_row = 0
for i, value in enumerate(col_dict.values()):
    if value >= max_val:
        max_row = i + 1
        max_val = value
# 이제, 최댓값이 몇번 째 열인지 알아내면 된다.
for k, v in col_dict.items():
    if v == max_val:
        max_col = k

print(max_val)
print(max_row, max_col)

'''
문제점:
1. col_dict의 사용방식이 올바르지 않음. 동일한 열번호가 나오면 데이터가 덮어쓰기 되어 행 정보가 사라짐
2. 

'''