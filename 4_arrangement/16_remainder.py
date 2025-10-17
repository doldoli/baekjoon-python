#4-8(3052)
import sys

result_list = []
for _ in range(10):
    line = int(sys.stdin.readline().strip())
    result_list.append(line % 42)
    

print(len(set(result_list)))