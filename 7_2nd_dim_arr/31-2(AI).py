mat = [list(map(int, input().split())) for _ in range(9)]

max_val = -1
max_row, max_col = 0, 0

for i in range(9):
    for j in range(9):
        if mat[i][j] > max_val:
            max_val = mat[i][j]
            max_row = i + 1
            max_col = j + 1

print(max_val)
print(max_row, max_col)

'''
그냥 데이터로 보고, 각각의 요소에 직접 접근할 생각
'''