#4-4(2562)
int_list = []
for _ in range(9):
    N = int(input())
    int_list.append(N)

max_val = max(int_list)
print(max_val, int_list.index(max_val) + 1 , sep = '\n')

'''
numbers = [int(input()) for _ in range(0)]
'''