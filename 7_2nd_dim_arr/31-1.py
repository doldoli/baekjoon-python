mat = [list(map(int, input().split())) for _ in range(9)]

# 각 행에 대해 최댓값과 그의 열을 찾음
col_ls = []
for i in range(9):
    max_c_val = 0
    for j in range(9):
        if mat[i][j] >= max_c_val:
            max_c_val = mat[i][j]
            max_col = j + 1
    col_ls.append([max_c_val, max_col])

# 이제 행별 최댓값을 비교하여 최댓값을 찾고 그때 행을 찾자.
max_val = 0
for i in range(9):
    if col_ls[i][0] >= max_val:
        max_val = col_ls[i][0]
        max_row = i + 1
        max_col = col_ls[i][1]
    
print(max_val)
print(max_row, max_col)