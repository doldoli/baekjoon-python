#4-2(10871)
import sys
N = int(sys.stdin.readline().strip()) 
# sys.stdin.readline() -> 표준 입력(키보드)에서 한줄을 읽어옴
#그 후 readline() 은 "5\n" 반환
# \n 도 공백 문자로 포함된다.
# 따라서 바로 int(sys.stdin.readline()) #int 앞뒤 공백, 개행문자 무시
# 혹은 int(sys.stdin.readline().strip()) 써도 됨
#int() 는 문자열 앞뒤 공백/줄바꿈 무시

num_sequence = list(map(int, input().split()))

max_val = max(num_sequence)
min_val = min(num_sequence)

print(min_val, max_val)