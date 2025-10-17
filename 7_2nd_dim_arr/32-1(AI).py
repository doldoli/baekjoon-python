mat = [input() for _ in range(5)]

max_len = max(len(row) for row in mat)
res_ls = []

for col in range(max_len):
    for row in range(5):
        if col < len(mat[row]):
            res_ls.append(mat[row][col])

res = "".join(res_ls)
print(res)